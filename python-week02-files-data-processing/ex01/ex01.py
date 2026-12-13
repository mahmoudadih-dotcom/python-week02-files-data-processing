import csv
import json
data = []
try:
    with open ("user.csv", "r") as file :
        r = csv.DictReader(file)
        if "name" not in r.fieldnames:
           print("missing part name")
           exit()
        if "age" not in r.fieldnames:
           print("missing part age")
           exit()
        if "email" not in r.fieldnames:
           print("missing part email")
           exit()
        for row in r:
           data.append(row)
except FileNotFoundError:
      print("Error: user.csv not found!")
      exit()
with open ("user.json", "w") as json_file :
    json.dump( data, json_file)
with open ("user.json", "r") as json_file :
    read_json = json.load( json_file)
with open ("user.txt", "w") as new_file:
    new_file.write(str(read_json))
