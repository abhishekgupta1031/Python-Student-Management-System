from src.services.add_student import add_student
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
                pass
            elif user_choice == "3":
                pass
                # Logic to find single student
            elif user_choice == "4":
                pass
                # Logic to update student
            elif user_choice == "5":
                pass
                # Logic to delete student
            elif user_choice == "6":
                # Logic to exit program
                break
            else:
                print("Wrong Input, Try Again")
main() # Start of Program