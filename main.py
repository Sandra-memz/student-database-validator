from validator import validate
from student_utils import (
    view_students,
    search_student,
    add_student
)
from file_manager import load_students, save_students

student_records = load_students()


def main():
    while True:
        print("\n==========================")
        print("STUDENT DATABASE VALIDATOR")
        print("==========================")
        print("1. Validate student records")
        print("2. View all students")
        print("3. Search student by ID")
        print("4. Add student")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            validate(student_records)
            input("\nPress Enter to return to the main menu...")

        elif choice == "2":
            view_students(student_records)

        elif choice == "3":
            search_student(student_records)

        elif choice == "4":
            add_student(student_records)
            save_students(student_records)

        elif choice == "5":
            save_students(student_records)
            print("\nThank you for using Student Database Validator!")
            print("Goodbye!")
            break

        else:
            print("Invalid option.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()