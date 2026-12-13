# ex01 — CSV to JSON Converter

## Project Overview

This project is part of my Python Week 02 learning journey.

The goal is to read data from a CSV file, convert it into JSON format, and save the converted data into new files.

## Features

- Read CSV files using `csv.DictReader()`.
- Convert CSV records into Python data structures.
- Export data into JSON format.
- Read JSON data using `json.load()`.
- Save output into files.
- Handle missing files using `try/except`.
- Check required CSV headers.

## Technologies & Concepts

- Python 3
- CSV
- JSON
- File Handling
- `csv.DictReader()`
- `json.dump()`
- `json.load()`
- `try/except`
- `FileNotFoundError`

## Input

The project uses a CSV file named:

`user.csv`

Example:

```csv
name,age,email
Mahmoud,18,mahmoud@gmail.com
Ahmad,22,ahmad@gmail.com
Sara,20,sara@gmail.com
```

## Output

The program generates:

- `userc.json` — converted JSON data.
- `userc.txt` — text representation of the loaded JSON data.

## What I Learned

Through this exercise, I learned:

1. How CSV files organize structured data.
2. How to convert CSV data into JSON.
3. The difference between `json.dump()` and `json.load()`.
4. How to read and write files in Python.
5. How to handle missing files using exceptions.
6. How to validate required CSV headers.

## Learning Objective

Understanding how Python processes structured data and converts it between different file formats.

---

**Project:** ex01  
**Week:** 02 — Files, Git and Debugging  
**Language:** Python
