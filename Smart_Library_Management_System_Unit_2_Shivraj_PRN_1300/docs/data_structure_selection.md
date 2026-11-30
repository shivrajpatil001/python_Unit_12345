# Data Structure Selection Report

| Structure | Ordered? | Changeable? | Duplicates? | Use in this project | Reason |
|---|---|---|---|---|---|
| String | Yes | No (immutable) | N/A | Titles, authors, categories, ISBN text | Text values and string processing |
| List | Yes | Yes | Allowed | Full book inventory and search results | Inventory grows, shrinks and is traversed |
| Tuple | Yes | No (immutable) | Allowed | ISBN parts and publication details | Fixed grouped values should not be accidentally edited |
| Set | No | Yes | Not allowed | Unique categories and authors | Automatically removes duplicate values |
| Dictionary | Insertion order | Yes | Keys unique | One complete book record | Named fields make records clear and easy to update |

## Decision guide
- Single piece of text → string.
- Ordered collection that changes → list.
- Fixed group of values → tuple.
- Unique values only → set.
- Named key–value fields → dictionary.
