# ex02 — Data Validation & Error Reporting

## Project Overview

This project is part of my Python Week 02 learning journey.

The goal is to read user data from a CSV file, validate each record, log invalid data, and generate a report showing the number of valid and invalid records.

## Features

- Read CSV files using `csv.DictReader()`.
- Validate user names, ages, and email addresses.
- Detect missing or invalid data.
- Log validation errors using Python's `logging` module.
- Count total, valid, and invalid records.
- Generate a report file named `report.txt`.
- Handle missing files using `try/except`.
- Check for required CSV columns.

## Technologies & Concepts

- Python 3
- CSV
- File Handling
- `csv.DictReader()`
- `logging`
- `try/except`
- `FileNotFoundError`
- `sys`
- Data Validation
- Conditional Statements
- Loops and Counters

## Input

The project uses a CSV file named:

`user.csv`

Example:

```csv
name,age,email
Mahmoud,18,mahmoud@gmail.com
Ahmad,22,ahmad@gmail.com
Sara,,sara@gmail.com
Omar,25,omar@gmail.com
```

## Output

The program generates two files:

- `error.log` — stores validation errors.
- `report.txt` — contains a summary of the processed records.

Example report:

```text
this total : 4
this is valid user : 3
this is invalid user : 1
```

## What I Learned

Through this project, I learned:

1. How to validate structured data.
2. How to use logging to record errors.
3. How to count valid and invalid records.
4. How to handle missing files and required columns.
5. How to generate reports using Python file handling.
6. How to use Boolean flags to track invalid records.

## Learning Objective

Understanding how to build a basic data validation system that processes CSV records, identifies errors, and generates a report.

---

**Project:** ex02  
**Week:** 02 — Files, Git and Debugging  
**Language:** Python
