# Smart Library Management System

**Student Name:** Shivraj  
**PRN:** 1300  
**Subject:** Python Programming – Unit 1

## Project overview
A menu-driven Python console application that helps a college librarian manage
book records. It supports adding books, displaying all books, searching by
Book ID or title, issuing copies, and accepting returns.

## Requirements
- Python 3.8 or later
- No third-party packages are required to run the application.

## Run the project
1. Extract the ZIP file.
2. Open the extracted `Smart_Library_Management_System_Shivraj_PRN_1300` folder.
3. Open Command Prompt or PowerShell in that folder.
4. Run:

   ```powershell
   python library_system.py
   ```

## Menu options
1. Add a New Book
2. Display All Books
3. Search a Book
4. Issue a Book
5. Return a Book
6. Exit

## Data handling
Book records are stored in a Python list of dictionaries while the program is
running. The records reset when the application is closed; persistent file or
database storage is outside the scope of this Unit 1 prototype.

## Project structure
```text
Smart_Library_Management_System_Shivraj_PRN_1300/
├── library_system.py
├── README.md
├── project_info.txt
├── docs/
│   ├── assignment_report.docx
│   ├── problem_statement.md
│   ├── requirements.md
│   ├── algorithms_and_pseudocode.md
│   ├── testing_report.md
│   └── flowcharts/
│       ├── add_book_flowchart.txt
│       └── issue_book_flowchart.txt
└── tests/
    └── test_library_system.py
```
