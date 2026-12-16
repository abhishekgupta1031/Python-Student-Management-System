import json


def delete_student():
    roll_number = input("Enter Roll Number:")
    all_students = {}
    DB_PATH = "src/db/data.json"
    with open(DB_PATH, "r") as file:
        all_students = json.load(file)

    if roll_number not in all_students:
        print("Student Record Not Found")
        return

    all_students.pop(roll_number)

    with open(DB_PATH,"w") as file:
        json.dump(all_students,file)

    print("✅ Student Deleted Successfully")