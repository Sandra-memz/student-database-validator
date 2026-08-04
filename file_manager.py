import json
import os


FILE_NAME = "students.json"


def load_students():
    """
    Load student records from the JSON file.
    If the file doesn't exist or is empty/corrupted,
    return an empty list.
    """

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_students(student_records):
    """
    Save all student records to the JSON file.
    """

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(student_records, file, indent=4)