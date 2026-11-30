# Problem Analysis — Eight Core Problems

| Problem | Inputs | Expected output | Required data | Suitable structure | Processing |
|---|---|---|---|---|---|
| Store multiple books | ID, title, author, category, ISBN, publication, price | New record saved | Book fields | List of dictionaries; tuples for fixed details | Validate ID, build dictionary, append |
| Search by title | Search title | Matching book details or not-found message | Titles | List of dictionaries and strings | Compare normalized title values |
| Display available books | Catalogue | Records with availability True | Availability flag | List and dictionaries | Filter records and display |
| Remove duplicate categories | Category from every record | Unique categories | Category strings | Set | Collect values and convert to set |
| Maintain author information | Author names | Unique authors or author matches | Author field | Set and list | Extract unique names; filter by author |
| Count available books | Catalogue | Count of available records | Availability flag | List and dictionaries | Increment count for True values |
| Organize by genre | Category values | Books grouped by category | Category and book records | Dictionary of lists | Group each book under its category |
| Maintain complete book information | Book attributes | One complete record per ID | All book fields | Dictionary | Store each named field as a key–value pair |
