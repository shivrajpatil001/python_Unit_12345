# Algorithms and Pseudocode

## Add a new book
1. Start.
2. Read Book ID, title, author, and total copies.
3. Reject an empty or duplicate ID.
4. Reject empty title/author or a non-positive/non-integer copy count.
5. Create a record with available copies equal to total copies.
6. Append the record and display success.
7. Stop.

## Search a book
1. Read a search term.
2. Compare it with each Book ID and title (case-insensitive).
3. Display matching records, or report no match.

## Issue a book
1. Read Book ID and locate the record.
2. If not found, report an error.
3. If available copies are greater than zero, reduce the count by one.
4. Otherwise report out of stock.

## Return a book
1. Read Book ID and locate the record.
2. If not found, report an error.
3. If available copies are below total copies, increase the count by one.
4. Otherwise report that all copies are already present.

## Display books
1. If the library is empty, display a message.
2. Otherwise print a formatted table of all book records.

## Main menu pseudocode
```text
BEGIN
  library <- empty list
  REPEAT
    DISPLAY menu
    READ choice
    IF choice = 1 CALL AddBook
    ELSE IF choice = 2 CALL DisplayBooks
    ELSE IF choice = 3 CALL SearchBook
    ELSE IF choice = 4 CALL IssueBook
    ELSE IF choice = 5 CALL ReturnBook
    ELSE IF choice = 6 EXIT
    ELSE DISPLAY invalid choice
  UNTIL choice = 6
END
```
