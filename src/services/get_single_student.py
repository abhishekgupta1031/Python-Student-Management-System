import json

def get_single_student():
    roll_number = input("Enter the roll number of student:")
    all_students = {}
    DB_PATH = "src/db/data.json"
    with open(DB_PATH, "r") as file:
        all_students = json.load(file)
    if roll_number  not in  all_students:
        print("Student Record Not Found")
        return

    student_data = all_students[roll_number]
    print("-" * 50)
    for key, value in student_data.items():
        print(f"{key}:  {value}")
    print("-" * 50)