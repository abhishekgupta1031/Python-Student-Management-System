import json
def update_student():
    roll_number = input("Enter Roll Number of Student: ")
    all_students = {}
    DB_PATH = "src/db/data.json"
    with open(DB_PATH, "r") as file:
        all_students = json.load(file)

    if roll_number not in all_students:
        print("Student Record Not Found")
        return
    user_name = input("Enter new name (Leave blank to not update):")
    user_class = input("Enter new class (Leave blank to not update):")
    math_marks = input("Enter new math marks (Leave blank to not update):")
    science_marks = input("Enter new science marks (Leave blank to not update):")
    computer_marks = input("Enter new computer marks(Leave blank to not update):")

    if len(user_name) !=0:
        all_students[roll_number]["name"] = user_name

    if len(user_class) != 0:
        all_students[roll_number]["class"] = user_class

    if len(math_marks)  !=0:
        all_students[roll_number]["math_marks"] = float(math_marks)

    if len(science_marks)  !=0:
        all_students[roll_number]["science_marks"] = float(science_marks)

    if len(computer_marks)  !=0:
        all_students[roll_number]["computer_marks"] = float(computer_marks)

    all_students[roll_number]["percentage"] = (
        all_students[roll_number]["math_marks"]
        +all_students[roll_number]["science_marks"]
        +all_students[roll_number]["computer_marks"]
    )/3

    with open(DB_PATH, "w") as file:
        json.dump(all_students, file)

    print(" ✅ Student Record Updated Successfully!")