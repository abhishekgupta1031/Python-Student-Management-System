import json


def get_all_students():
    # Reading the db
    DB_PATH = "src/db/data.json"
    with open(DB_PATH,"r") as file:
        all_students_data = json.load(file)
        print(all_students_data)