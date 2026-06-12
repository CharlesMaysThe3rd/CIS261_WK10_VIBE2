#Charles Mays
#CIS261
#Vibe Code

import os
from StudentGradeCalculator import DATA_FILE


def get_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or value > 100:
                print("Please enter a score between 0 and 100.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric score.")


def normalize_input(prompt):
    return input(prompt).strip()


def calculate_average_score(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_letter_grade(average_score):
    if average_score >= 90:
        return "A"
    if average_score >= 80:
        return "B"
    if average_score >= 70:
        return "C"
    if average_score >= 60:
        return "D"
    return "F"


def load_student_records(filename):
    records = []
    if not os.path.exists(filename):
        print(f"No existing data file found. Starting with an empty record list.")
        return records

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping malformed line in data file: {line}")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    record = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                except ValueError:
                    print(f"Skipping invalid score line in data file: {line}")
                    continue

                records.append(record)
        print(f"Loaded {len(records)} student record(s) from {filename}.")
    except OSError as error:
        print(f"Error loading student records from {filename}: {error}")

    return records


def save_student_records(filename, records):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for record in records:
                file.write(
                    f"{record['name']}|{record['id']}|{record['test1']:.2f}|{record['test2']:.2f}|{record['test3']:.2f}|{record['average']:.2f}|{record['grade']}\n"
                )
        print(f"Successfully saved {len(records)} record(s) to {filename}.")
    except OSError as error:
        print(f"Error saving student records to {filename}: {error}")


def create_student_record(name, student_id, test1, test2, test3):
    average = calculate_average_score(test1, test2, test3)
    grade = calculate_letter_grade(average)
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }


def display_students(records):
    if not records:
        print("No student records available.")
        return

    name_width = max(max((len(rec["name"]) for rec in records), default=4), 10)
    id_width = max(max((len(rec["id"]) for rec in records), default=10), 10)

    header = (
        f"{'Name'.ljust(name_width)}  {'ID'.ljust(id_width)}  Test 1   Test 2   Test 3   Average   Grade"
    )
    print(header)
    print("-" * len(header))

    for record in records:
        print(
            f"{record['name'].ljust(name_width)}  {record['id'].ljust(id_width)}  "
            f"{record['test1']:.2f}   {record['test2']:.2f}   {record['test3']:.2f}   "
            f"{record['average']:.2f}     {record['grade']}"
        )


def display_class_statistics(records):
    if not records:
        print("No records available to calculate class statistics.")
        return

    averages = [record["average"] for record in records]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("----------------")
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")


def search_students(records):
    search_name = normalize_input("Enter name to search: ")
    if not search_name:
        print("Search term cannot be empty.")
        return

    matches = [
        rec for rec in records
        if search_name.lower() in rec["name"].lower()
    ]

    if not matches:
        print(f"No students found matching '{search_name}'.")
        return

    print(f"Found {len(matches)} matching student(s):")
    display_students(matches)


def add_student_record(records):
    print("\nAdd New Student Record")
    print("----------------------")

    name = normalize_input("Enter student name: ")
    if not name:
        print("Student name cannot be empty.")
        return

    student_id = normalize_input("Enter student ID: ")
    if not student_id:
        print("Student ID cannot be empty.")
        return

    test1 = get_float_input("Enter Test 1 score (0-100): ")
    test2 = get_float_input("Enter Test 2 score (0-100): ")
    test3 = get_float_input("Enter Test 3 score (0-100): ")

    record = create_student_record(name, student_id, test1, test2, test3)
    records.append(record)
    print(f"Student record for {name} added successfully.")


def prompt_menu():
    print("\nStudent Grade Calculator")
    print("-------------------------")
    print("1. Add new student record")
    print("2. Display all student records")
    print("3. Search student by name")
    print("4. Display class statistics")
    print("ESC. Exit program")
    return input("Choose an option (1, 2, 3, 4, ESC): ")


def main():
    print("Welcome to the Student Grade Calculator.")
    records = load_student_records(DATA_FILE)

    while True:
        choice = prompt_menu()
        if choice == "1":
            add_student_record(records)
            save_student_records(DATA_FILE, records)
        elif choice == "2":
            display_students(records)
        elif choice == "3":
            search_students(records)
        elif choice == "4":
            display_class_statistics(records)
        elif choice == "\x1b" or choice.lower() == "esc":
            print("Saving records and exiting...")
            save_student_records(DATA_FILE, records)
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please enter 1, 2, 3, 4, or ESC.")


if __name__ == "__main__":
    main()
