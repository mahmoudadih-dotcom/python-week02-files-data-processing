import logging
import csv
import sys
logging.basicConfig(filename="error.log", level=logging.ERROR)
total_rows = 0
invalid_rows = 0
try :
    with open("user.csv", "r") as file :
        read = csv.DictReader(file)
        required_columns = ["name", "age", "email"]
        if not all(col in read.fieldnames for col in required_columns):
            logging.error("Missing required columns")
            sys.exit()
        for row in read :
            total_rows += 1
            row_invalid = False
            age = row["age"]
            name = row["name"]
            email = row["email"]
            if not age.isdigit() :
                logging.error(f"{name if name else 'unknown'} age invalid")
                row_invalid = True
            if  not name.strip() :
                logging.error(f"unknown  {email if  email else ' no thir is has email'} name invalid")
                row_invalid = True

            if not email.strip() or "@" not in email :
                logging.error(f"{name if name else 'unknown' } email invalid ")
                row_invalid = True
            if row_invalid :
                invalid_rows += 1
except FileNotFoundError:
    logging.error("CSV file not found") 
valid_rows = total_rows - invalid_rows
with open ("report.txt", "w") as report :
    report.write(f"this total : {total_rows}\nthis is valid user : {valid_rows}\n this is invalid user :{invalid_rows}")
   
