# Smart Library Management System — Unit 2

**Student Name:** Shivraj  
**PRN:** 1300  
**Subject:** Python Programming — Data Structures and Collection Management

## Overview
This Unit 2 extension of the Unit 1 library project demonstrates all five Python
built-in data structures: strings, lists, tuples, sets and dictionaries.

- A **list** stores the catalogue.
- A **dictionary** stores each complete book record.
- **Tuples** store fixed ISBN and publication details.
- **Sets** identify unique categories and authors.
- **Strings** store and process titles, author names and other text.

## Requirements
Python 3.8 or later. No external packages are needed for the application.

## Run
Open a terminal in this folder and execute:

```powershell
python library_system.py
```

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Folder contents
See `docs/` for the design report, problem analysis, algorithms, flowcharts,
pseudocode, testing report and collection integration explanation. See
`programs/` for separate demonstrations of each data structure.

The catalogue is held in memory while the program runs. Data is reset when
the application closes; database/file persistence is not required by this
Unit 2 brief.
