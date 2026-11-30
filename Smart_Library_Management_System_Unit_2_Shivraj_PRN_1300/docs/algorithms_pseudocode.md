# Algorithms and Pseudocode

Each operation follows the assignment pattern: numbered algorithm, flowchart, pseudocode.

## 1. Add a new book
**Algorithm:** Read all book details; check for an existing ID; validate required fields and price; create a dictionary with ISBN/publication tuples; append it to the catalogue; show confirmation.

```text
START
 READ book details
 IF ID already exists THEN DISPLAY "Book already exists"
 ELSE
   VALIDATE required fields and price
   CREATE book dictionary
   APPEND dictionary to library list
   DISPLAY success
 END IF
STOP
```
Flowchart: `START → Read details → ID exists? → Yes: show duplicate message → STOP; No: validate details → valid? → No: show error → STOP; Yes: create dictionary → append to list → show success → STOP`

## 2. Search by title
**Algorithm:** Read title; compare case-insensitively against each book title; display matching records; if none match, display Book Not Found.

```text
START
 READ title
 SET found = False
 FOR EACH book IN library
   IF normalized title matches THEN DISPLAY book; SET found = True
 IF found = False THEN DISPLAY "Book Not Found"
STOP
```
Flowchart: `START → Read title → Check each book → Match? → Yes: display result; No: continue → Any match? → No: display not found → STOP`

## 3. Update book details
**Algorithm:** Read ID; locate record; check that requested field is allowed; validate new value; update field and confirm; otherwise show an error.

```text
START
 READ book_id
 FIND matching book
 IF not found THEN DISPLAY "Book Not Found"
 ELSE READ field and new_value
   IF field is allowed and value is valid THEN UPDATE field; DISPLAY success
   ELSE DISPLAY error
STOP
```
Flowchart: `START → Read ID → Record found? → No: not found → STOP; Yes: read field/value → valid field/value? → No: error → STOP; Yes: update dictionary → confirmation → STOP`

## 4. Remove duplicate categories
**Algorithm:** Collect every category; convert the list to a set; display unique categories.

```text
START
 CREATE empty category list
 FOR EACH book IN library: APPEND category
 CONVERT category list TO set
 DISPLAY set
STOP
```
Flowchart: `START → Collect categories → Convert to set → Display unique categories → STOP`

## 5. Count available books
**Algorithm:** Set count to zero; inspect every book; add one when available is True; display count.

```text
START
 SET count = 0
 FOR EACH book IN library
   IF book.available == True THEN count = count + 1
 DISPLAY count
STOP
```
Flowchart: `START → Set count to zero → Check each record → Available? → Yes: increment → Continue → Display count → STOP`

## 6. Find books by author
**Algorithm:** Read author; create empty results list; append records whose author matches; display matches or a not-found message.

```text
START
 READ author
 CREATE empty matches list
 FOR EACH book IN library
   IF author matches THEN APPEND book
 IF matches empty THEN DISPLAY no books found
 ELSE DISPLAY matches
STOP
```
Flowchart: `START → Read author → Check each record → Match? → Yes: add to results; No: continue → Results empty? → Display result/message → STOP`

## 7. Sort books alphabetically
**Algorithm:** Extract titles; sort alphabetically; display sorted titles without changing original catalogue order.

```text
START
 CREATE titles list from library
 SORT titles alphabetically
 DISPLAY titles
STOP
```
Flowchart: `START → Extract titles → Sort list → Display sorted titles → STOP`

## 8. Display available books
**Algorithm:** Create a filtered list of records where availability is True; if empty display a message; otherwise display records.

```text
START
 CREATE empty available list
 FOR EACH book IN library
   IF book.available == True THEN APPEND book
 IF available list empty THEN DISPLAY no available books
 ELSE DISPLAY available list
STOP
```
Flowchart: `START → Filter available records → Is result empty? → Yes: display empty message; No: display records → STOP`
