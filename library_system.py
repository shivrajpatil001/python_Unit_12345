"""
SMART LIBRARY MANAGEMENT SYSTEM — UNIT 2
Student: Shivraj | PRN: 1300

Integrated demonstration of strings, lists, tuples, sets and dictionaries.
The catalogue is a list of book dictionaries; ISBN and publication details
are tuples; unique categories/authors are calculated with sets.
"""

library = []


def add_book(book_id, title, author, category, isbn, publication, price, shelf_number):
    """Add one book dictionary; ISBN and publication details are fixed tuples."""
    book_id = str(book_id).strip()
    if not book_id:
        return False, "Book ID cannot be empty."
    if any(book["book_id"].casefold() == book_id.casefold() for book in library):
        return False, "Book already exists."

    title = str(title).strip().title()
    author = str(author).strip()
    category = str(category).strip().title()
    if not title or not author or not category:
        return False, "Title, author and category cannot be empty."
    if not isinstance(isbn, tuple):
        return False, "ISBN must be stored as a tuple."
    if not isinstance(publication, tuple):
        return False, "Publication details must be stored as a tuple."
    try:
        price = float(price)
        if price < 0:
            return False, "Price cannot be negative."
    except (TypeError, ValueError):
        return False, "Price must be numeric."

    library.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "isbn": isbn,
        "publication": publication,
        "price": price,
        "available": True,
        "shelf_number": str(shelf_number).strip(),
    })
    return True, "Book added successfully."


def search_by_title(title):
    """Find a book by exact title, ignoring case and surrounding spaces."""
    query = str(title).strip().casefold()
    return [book for book in library if book["title"].casefold() == query]


def update_book(book_id, field, new_value):
    """Update an allowed editable field of a book record."""
    allowed = {"title", "author", "category", "price", "shelf_number", "available"}
    book = next((b for b in library if b["book_id"].casefold() == str(book_id).casefold()), None)
    if book is None:
        return False, "Book Not Found."
    if field not in allowed:
        return False, "Field cannot be updated."
    if field == "price":
        try:
            new_value = float(new_value)
            if new_value < 0:
                return False, "Price cannot be negative."
        except (TypeError, ValueError):
            return False, "Price must be numeric."
    elif field == "available":
        if not isinstance(new_value, bool):
            return False, "Availability must be True or False."
    elif field in {"title", "category"}:
        new_value = str(new_value).strip().title()
        if not new_value:
            return False, "Value cannot be empty."
    else:
        new_value = str(new_value).strip()
        if not new_value:
            return False, "Value cannot be empty."
    book[field] = new_value
    return True, "Book updated successfully."


def remove_book(book_id):
    """Remove a book record by its unique ID."""
    for index, book in enumerate(library):
        if book["book_id"].casefold() == str(book_id).strip().casefold():
            removed = library.pop(index)
            return True, f"Removed: {removed['title']}"
    return False, "Book Not Found."


def unique_categories():
    """Return a set containing each category exactly once."""
    return {book["category"] for book in library}


def unique_authors():
    """Return a set containing each author exactly once."""
    return {book["author"] for book in library}


def count_available_books():
    """Count records whose available flag is True."""
    return sum(1 for book in library if book["available"] is True)


def find_by_author(author_name):
    """Return every book written by the given author (case-insensitive)."""
    query = str(author_name).strip().casefold()
    return [book for book in library if book["author"].casefold() == query]


def sorted_titles():
    """Return book titles in alphabetical order without changing the catalogue."""
    return sorted(book["title"] for book in library)


def display_books():
    """Display the catalogue in a readable table."""
    if not library:
        print("No books in the library.")
        return
    print(f"{'ID':<9}{'TITLE':<28}{'AUTHOR':<24}{'CATEGORY':<16}{'AVAILABLE':<10}")
    print("-" * 87)
    for book in library:
        print(f"{book['book_id']:<9}{book['title']:<28}{book['author']:<24}"
              f"{book['category']:<16}{str(book['available']):<10}")


def display_menu():
    print("\\n===== SMART LIBRARY MANAGEMENT SYSTEM — UNIT 2 =====")
    print("1. Add book")
    print("2. Display all books")
    print("3. Search by title")
    print("4. Update book details")
    print("5. Remove a book")
    print("6. Show unique categories and authors")
    print("7. Count available books")
    print("8. Find books by author")
    print("9. Display titles alphabetically")
    print("10. Exit")


def main():
    """Run the interactive menu."""
    while True:
        display_menu()
        choice = input("Enter choice (1-10): ").strip()
        if choice == "1":
            values = [
                input("Book ID: "), input("Title: "), input("Author: "),
                input("Category: "), input("ISBN prefix: "), input("ISBN number: "),
                input("Publication year: "), input("Edition: "), input("Publisher: "),
                input("Price: "), input("Shelf number: ")
            ]
            ok, message = add_book(
                *values[:4], (values[4], values[5]),
                (values[6], values[7], values[8]), values[9], values[10]
            )
            print(message)
        elif choice == "2":
            display_books()
        elif choice == "3":
            matches = search_by_title(input("Enter title: "))
            print(matches if matches else "Book Not Found.")
        elif choice == "4":
            book_id = input("Book ID: ")
            field = input("Field (title/author/category/price/shelf_number): ").strip()
            value = input("New value: ")
            ok, message = update_book(book_id, field, value)
            print(message)
        elif choice == "5":
            print(remove_book(input("Book ID: "))[1])
        elif choice == "6":
            print("Unique categories:", unique_categories())
            print("Unique authors:", unique_authors())
        elif choice == "7":
            print("Available book records:", count_available_books())
        elif choice == "8":
            matches = find_by_author(input("Author name: "))
            print(matches if matches else "No books found for this author.")
        elif choice == "9":
            print("\\n".join(sorted_titles()) or "No books in the library.")
        elif choice == "10":
            print("Thank you for using the Smart Library Management System.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
