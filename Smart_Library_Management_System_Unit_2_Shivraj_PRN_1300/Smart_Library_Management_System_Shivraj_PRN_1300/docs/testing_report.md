# Testing and Debugging Report

The following test scenarios are included in the assignment specification and
can be checked manually through the console menu.

| Test | Action | Expected result |
|---|---|---|
| 1 | Add a valid book | Book is added; available = total |
| 2 | Add a duplicate Book ID | Duplicate is rejected |
| 3 | Enter non-numeric copies | Validation message; program continues |
| 4 | Display books | Formatted book list appears |
| 5 | Search for an existing title | Matching book is displayed |
| 6 | Search for a missing title | No matching book found |
| 7 | Issue an available book | Available count decreases by one |
| 8 | Issue when stock is zero | Out-of-stock message |
| 9 | Return an issued book | Available count increases by one |
| 10 | Return when all copies are present | Return is rejected |
| 11 | Enter an invalid menu choice | Invalid-choice message |
| 12 | Choose Exit | Program exits cleanly |

The Python source also includes automated unit tests in `tests/`.
