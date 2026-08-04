import re


def find_invalid_field(
    student_id,
    name,
    age,
    gender,
    course,
    year,
    email
):
    constraints = {
        "student_id":
            isinstance(student_id, str)
            and re.fullmatch(r"S\d+", student_id, re.IGNORECASE),

        "name":
            isinstance(name, str)
            and name.strip() != "",

        "age":
            isinstance(age, int)
            and 16 <= age <= 100,

        "gender":
            isinstance(gender, str)
            and gender.lower() in ("male", "female", "other"),

        "course":
            isinstance(course, str)
            and course.strip() != "",

        "year":
            isinstance(year, int)
            and 1 <= year <= 4,

        "email":
            isinstance(email, str)
            and re.fullmatch(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                email
            )
    }

    return [key for key, value in constraints.items() if not value]


def validate(data):

    if not isinstance(data, (list, tuple)):
        print("Invalid format: expected a list or tuple.")
        return False

    required_keys = {
        "student_id",
        "name",
        "age",
        "gender",
        "course",
        "year",
        "email"
    }

    is_invalid = False

    for index, student in enumerate(data):

        if not isinstance(student, dict):
            print(
                f"Invalid format: expected a dictionary at position {index}."
            )
            is_invalid = True
            continue

        if set(student.keys()) != required_keys:
            print(
                f"Invalid keys in record at position {index}."
            )
            is_invalid = True
            continue

        invalid_fields = find_invalid_field(**student)

        for field in invalid_fields:
            print(
                f"Invalid '{field}: {student[field]}' "
                f"at position {index}."
            )
            is_invalid = True

    if is_invalid:
        print("\n Validation Failed.")
        return False

    print("\nAll student records are valid!")
    return True