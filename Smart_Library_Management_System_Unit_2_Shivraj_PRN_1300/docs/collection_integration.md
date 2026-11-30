# Collection Integration Report

The integrated program uses all five data structures together.

1. **Dictionary:** One book is a dictionary with keys such as `book_id`, `title`,
   `author`, `category`, `available`, `price` and `shelf_number`.
2. **List:** The `library` list contains all book dictionaries, allowing the
   catalogue to grow and be traversed.
3. **Tuple:** ISBN components and publication details are stored as tuples
   because they are fixed grouped values.
4. **Set:** `unique_categories()` and `unique_authors()` return sets, so repeated
   categories/authors appear only once.
5. **String:** Text fields are cleaned with `strip()`, normalized with
   `casefold()` for comparisons, and formatted for display.

The main `library_system.py` file demonstrates the combined implementation.
