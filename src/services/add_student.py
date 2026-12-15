# roll_number, name,  maths marks, science marks, computer marks, percentage,class

import json # Importing  json module
def add_student():
    # Taking valid integer from user as roll number
    roll_number = int(input("Enter Roll Number:"))
    #Checking if roll number is unique
    DB_PATH = "src/db/data.json"
    all_students ={}
    with open(DB_PATH, "r") as file:
            all_students = json.load(file)

    if str(roll_number)in all_students:
        print("Roll Number must be unique")
        return

    # Taking details from user
    user_name = input("Enter Student name: ")
    user_class = input("Enter Student Class: ")
    math_marks = float(input("Enter Maths Marks: "))
    science_marks = float(input("Enter Science Marks: "))
    computer_marks = float(input("Enter Computer Marks: "))


    # Student Data
    Stu_data = {
        "name": user_name,
        "class":user_class,
        "maths_marks":math_marks,
        "science_marks": science_marks,
        "computer_marks":computer_marks,
        "percentage": (math_marks+science_marks+computer_marks)/3,
    }
        # Adding new student in all_student

    with open(DB_PATH, "w") as file:
        all_students[roll_number] = Stu_data
        json.dump(all_students,file, indent=4)

    print("✅ Student Added Successfully!")