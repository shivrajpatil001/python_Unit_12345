import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import library_system as app


class LibraryUnit2Tests(unittest.TestCase):
    def setUp(self):
        app.library.clear()

    def add_sample(self, book_id="B1042", title="the great gatsby",
                   author="F. Scott Fitzgerald", category="Fiction"):
        return app.add_book(book_id, title, author, category,
                            ("978", "0743273565"),
                            (2020, "3rd Edition", "Pearson"), 10.99, "A-14")

    def test_add_book_and_data_types(self):
        ok, message = self.add_sample()
        self.assertTrue(ok)
        self.assertIsInstance(app.library, list)
        self.assertIsInstance(app.library[0], dict)
        self.assertIsInstance(app.library[0]["isbn"], tuple)
        self.assertEqual(app.library[0]["title"], "The Great Gatsby")

    def test_duplicate_id_rejected_case_insensitively(self):
        self.add_sample()
        ok, _ = self.add_sample(book_id="b1042")
        self.assertFalse(ok)
        self.assertEqual(len(app.library), 1)

    def test_search_is_case_insensitive(self):
        self.add_sample()
        self.assertEqual(len(app.search_by_title("THE GREAT GATSBY")), 1)

    def test_update_book(self):
        self.add_sample()
        ok, _ = app.update_book("B1042", "category", "history")
        self.assertTrue(ok)
        self.assertEqual(app.library[0]["category"], "History")

    def test_invalid_update_field(self):
        self.add_sample()
        ok, _ = app.update_book("B1042", "isbn", "new")
        self.assertFalse(ok)

    def test_remove_book(self):
        self.add_sample()
        ok, _ = app.remove_book("B1042")
        self.assertTrue(ok)
        self.assertEqual(app.library, [])

    def test_unique_categories_and_authors(self):
        self.add_sample()
        app.add_book("B2", "Dune", "Frank Herbert", "Fiction",
                     ("978", "0441172719"), (1965, "1st", "Chilton"), 9, "B-2")
        self.assertEqual(app.unique_categories(), {"Fiction"})
        self.assertEqual(len(app.unique_authors()), 2)

    def test_available_count_and_author_search(self):
        self.add_sample()
        app.update_book("B1042", "available", False)
        self.assertEqual(app.count_available_books(), 0)
        self.assertEqual(len(app.find_by_author("f. scott fitzgerald")), 1)

    def test_sorted_titles_and_empty_search(self):
        self.add_sample(title="zebra")
        app.add_book("B2", "alpha", "Author Two", "History",
                     ("978", "0000000000"), (2000, "1st", "Press"), 5, "C-1")
        self.assertEqual(app.sorted_titles(), ["Alpha", "Zebra"])
        app.library.clear()
        self.assertEqual(app.search_by_title("anything"), [])


if __name__ == "__main__":
    unittest.main()
