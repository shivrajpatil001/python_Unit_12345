"""Basic unit tests for the library record logic."""

import unittest
from unittest.mock import patch
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import library_system


class LibrarySystemTests(unittest.TestCase):
    def setUp(self):
        library_system.library.clear()

    @patch("builtins.input", side_effect=["B101", "Python Programming", "R. Nair", "3"])
    def test_add_book(self, _):
        library_system.add_book()
        self.assertEqual(len(library_system.library), 1)
        self.assertEqual(library_system.library[0]["available_copies"], 3)

    @patch("builtins.input", side_effect=["B101", "Python Programming", "R. Nair", "2"])
    def test_issue_book_reduces_available_count(self, _):
        library_system.library.append({
            "book_id": "B101", "title": "Python Programming", "author": "R. Nair",
            "total_copies": 2, "available_copies": 2
        })
        library_system.issue_book()
        self.assertEqual(library_system.library[0]["available_copies"], 1)

    @patch("builtins.input", side_effect=["B101"])
    def test_return_book_increases_available_count(self, _):
        library_system.library.append({
            "book_id": "B101", "title": "Python Programming", "author": "R. Nair",
            "total_copies": 2, "available_copies": 1
        })
        library_system.return_book()
        self.assertEqual(library_system.library[0]["available_copies"], 2)


if __name__ == "__main__":
    unittest.main()
