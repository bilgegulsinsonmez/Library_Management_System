# Library Management System (MySQL + MongoDB)

A CLI-based Library Management System integrating **relational (MySQL)** and **non-relational (MongoDB)** databases.  
The system manages **books, students, librarians, borrow/return operations, XML exports, and student reviews**, while ensuring data integrity with **constraints, triggers, and stored procedures**.

---

## Project Overview

This project combines:
- **MySQL** for core library data and transactional operations
- **MongoDB** for scalable review storage
- **Python CLI** for a user-friendly terminal experience (color-coded outputs)

---

## System Components

### Relational Database (MySQL)
- Tables: `Books`, `Students`, `Librarians`, `Borrowing`, `Borrowing_Log`
- `Books` includes **JSON metadata** using MySQL `JSON` type
- Triggers:
  - Automatic stock updates
  - Student borrow limits
  - Borrowing logs
- Stored Procedure:
  - `ListOverdueBooks()` to list overdue borrowings

### XML Export
- Borrowing records exported to **XML** via a Python script using:
  - `xml.etree.ElementTree`

### NoSQL (MongoDB)
- Reviews stored in:
  - `library_reviews.book_reviews`
- `review_utils.py` provides:
  - `add_review()`
  - `get_all_reviews()`

### CLI Terminal Interface
Features:
- Welcome screen with student name/ID input
- Menu options:
  1. Search for books  
  2. Borrow a book  
  3. Return a book  
  4. View overdue books  
  5. Add a review  
- Color-coded output with `colorama`
- Direct connection to **MySQL** and **MongoDB**

---

## Technologies Used

- **MySQL**
- **MongoDB**
- **Python**
  - `mysql-connector-python`
  - `pymongo`
  - `colorama`
  - `xml.etree.ElementTree`

---

## Folder Structure
Library_Management_System_Project/
├── SQL/
├── MongoDB/
│ └── review_utils.py
├── Python_XML_Export/
├── CLI/
│ ├── cli.py
│ ├── db_utils.py
│ ├── requirements.txt
├── Extras/
│ └── CLI_Run_Instructions.txt
├── Project_Report.docx


---

## Setup & Run

### 1) Install dependencies
```bash
pip install -r CLI/requirements.txt

2) Configure database connections
Update connection settings inside:
CLI/db_utils.py (MySQL)
MongoDB/review_utils.py (MongoDB)

3) Run CLI
python CLI/cli.py


Outcome
All components were successfully implemented and integrated:
Database logic (constraints/triggers/procedure)
Working CLI
XML export support
JSON usage in MySQL
MongoDB integration for flexible review handling



