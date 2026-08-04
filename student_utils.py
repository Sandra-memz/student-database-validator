def display_student(student):
    print(f"Student ID: {student['student_id']}")
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Gender: {student['gender']}")
    print(f"Course: {student['course']}")
    print(f"Year: {student['year']}")
    print(f"Email: {student['email']}")
    print("-" * 30)


def view_students(student_records):
    print("\n===== ALL STUDENTS =====")

    if len(student_records) == 0:
        print("No student records found.")
    else:
        print(f"Total Students: {len(student_records)}\n")

        for student in student_records:
            display_student(student)

    input("Press Enter to return to the main menu...")


def search_student(student_records):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ")

    found = False

    for student in student_records:

        if student["student_id"].lower() == student_id.lower():

            print("\n===== STUDENT FOUND =====\n")
            display_student(student)

            found = True
            break

    if not found:
        print("\nStudent not found.")

    input("Press Enter to return to the main menu...")


def add_student(student_records):

    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ")

    duplicate = False

    for student in student_records:
        if student["student_id"].lower() == student_id.lower():
            duplicate = True
            break

    if duplicate:
        print("\nStudent ID already exists.")
        input("Press Enter to return to the main menu...")
        return

    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
        year = int(input("Enter Year: "))

    except ValueError:
        print("\nAge and Year must be numbers.")
        input("Press Enter to return to the main menu...")
        return

    gender = input("Enter Gender: ")
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    new_student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "gender": gender,
        "course": course,
        "year": year,
        "email": email
    }

    student_records.append(new_student)

    print("\nStudent added successfully!")

    input("Press Enter to return to the main menu...")