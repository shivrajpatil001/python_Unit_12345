"""Dictionary keys, values, items, get, update and pop."""
book = {
    "book_id": "B1042",
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "category": "Fiction",
    "available": True,
    "price": 12.99,
}
print("Keys:", list(book.keys()))
print("Values:", list(book.values()))
print("Items:", list(book.items()))
print("Price:", book.get("price", 0))
book.update({"available": False, "shelf_number": "A-14"})
print("Updated record:", book)
removed_shelf = book.pop("shelf_number")
print("Removed shelf:", removed_shelf)
