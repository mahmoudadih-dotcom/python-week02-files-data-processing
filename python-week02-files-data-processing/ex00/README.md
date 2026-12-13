# ex00 - CSV Data Validation

## 📌 Description
A Python project that reads user data from a CSV file and validates each row.

The program checks user information and identifies missing or invalid data.

## 🛠️ Technologies
- Python 3
- CSV Module
- Dictionaries
- Lists
- If / Else Conditions
- Try / Except
- For Loops
- String Methods

## 📂 Project Structure

```text
ex00/
├── ex00.py
├── user.csv
└── README.md
```

## ✅ Validation Rules

The program checks three fields:

### 1. Name
- Name must not be empty.
- Extra spaces are removed using `strip()`.

### 2. Age
- Age must be a valid integer.
- Age must be greater than zero.
- Invalid values are handled using `try/except`.

### 3. Email
- Email must not be empty.
- Email must contain `@`.

## 📊 Example Input

```csv
name,age,email
Mahmoud,18,mahmoud@gmail.com
Sara,,sara@gmail.com
Ahmad,22,ahmadgmail.com
Omar,25,omar@gmail.com
```

## 💻 Example Output

```text
Mahmoud: Valid User

Sara: Invalid User
- Age is missing or invalid

Ahmad: Invalid User
- Email is invalid

Omar: Valid User
```

## 🎯 What I Learned

- Reading CSV files using `csv.DictReader`.
- Accessing data using dictionaries.
- Validating user input.
- Handling exceptions with `try/except`.
- Collecting errors using lists and `append()`.
- Using loops and conditional statements.

## 🚀 How to Run

```bash
python3 ex00.py
```

## 📌 Project Status

Completed: CSV reading and row validation.

Next improvement: Save valid rows into a separate CSV file.
