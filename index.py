from src.services.add_student import add_student
from src.services.get_all_students import get_all_students
from src.services.get_single_student import get_single_student
from src.services.update_student import update_student
from src.services.delete_student import delete_student
def main():
        while True:
            print("""
    ====================================
    Welcome To Student Management System
    ====================================
    Enter 1 to add student
    2 to get all student
    3 to find single student
    4 to update student details
    5 to delete student
    6 to exit
    ====================================
    """)

            user_choice = input("Enter Your Choice:")
            if user_choice == "1":
                # Logic to add student
                add_student()
            elif user_choice == "2":
                # Logic to get all students
                get_all_students()
            elif user_choice == "3":
                # Logic to find single student
                get_single_student()
            elif user_choice == "4":
                # Logic to update student
                update_student()
            elif user_choice == "5":
                # Logic to delete student
                delete_student()
            elif user_choice == "6":
                # Logic to exit program
                break
            else:
                print("Wrong Input, Try Again")
main() # Start of Program