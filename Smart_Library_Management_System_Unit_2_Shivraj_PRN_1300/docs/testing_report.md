# Program Testing Report

| Test | Input/action | Expected result |
|---|---|---|
| Normal | Add a new book with valid fields | Record is added |
| Duplicate | Add same Book ID again | Duplicate rejected |
| Search | Search for an existing title | Matching record returned |
| Boundary | Search an empty catalogue | Empty result; no crash |
| Invalid | Update an unknown field | Update rejected |
| Invalid | Enter non-numeric price | Validation error |
| Set | Add books with repeated categories | Unique set contains category once |
| Count | One available and one unavailable book | Count is 1 |
| Author | Search existing author | Matching records returned |
| Sort | Titles entered in mixed order | Alphabetical list returned |
| Remove | Remove an existing ID | Record removed |
| Remove boundary | Remove unknown ID | Not-found message |

## Trace table: adding one book

| Step | Action | Result |
|---|---|---|
| 1 | Catalogue before operation | `[]` |
| 2 | Check duplicate ID | No duplicate found |
| 3 | Normalize title | `The Great Gatsby` |
| 4 | Build record | Dictionary with tuple fields |
| 5 | Append record | Catalogue contains one dictionary |
| 6 | Return status | `Book added successfully.` |

## Trace table: unique categories

| Step | Category read | Set after insertion |
|---|---|---|
| 1 | Fiction | `{Fiction}` |
| 2 | Sci-Fi | `{Fiction, Sci-Fi}` |
| 3 | Fiction | unchanged; duplicate ignored |
| 4 | History | `{Fiction, Sci-Fi, History}` |

Automated tests are provided in `tests/test_library_system.py`.
