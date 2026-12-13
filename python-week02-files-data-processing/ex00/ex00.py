import csv

with open("user.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        errors = []

        # Check Name
        name = row["name"].strip()

        if name == "":
            errors.append("Name is missing")

        # Check Age
        try:
            integer_age = int(row["age"])

            if integer_age <= 0:
                errors.append("Age is invalid")

        except ValueError:
            errors.append("Age is missing or invalid")

        # Check Email
        email = row["email"].strip()

        if email == "" or "@" not in email:
            errors.append("Email is invalid")

        # Display Result
        if len(errors) == 0:
            print(f"{name}: Valid User")
        else:
            print(f"{name if name else 'Unknown User'}: Invalid User")

            for error in errors:
                print(f"- {error}")
