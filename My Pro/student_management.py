import csv
import os

FILE_NAME = "students.csv"

students = []


# Calculate grade
def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Add students
def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return
    if any(s["name"].lower() == name.lower() for s in students):
        print("Student already exists.")
        return

    try:
        math = float(input("Enter Math score: "))
        science = float(input("Enter Science score: "))
        english = float(input("Enter English score: "))

        marks = [math, science, english]

        if any(mark < 0 or mark > 100 for mark in marks):
            print("Scores must be between 0 and 100.")
            return

        total = sum(marks)
        average = total / len(marks)
        grade = calculate_grade(average)

        student = {
            "name": name,
            "math": math,
            "science": science,
            "english": english,
            "total": total,
            "average": average,
            "grade": grade,
        }

        students.append(student)

        print(f"Student {name} added successfully.")
        print(f"Average: {average:.2f}")
        print(f"Grade: {grade}")

    except ValueError:
        print("Invalid input. Please enter numeric values for scores.")


# View students
def dispay_students():
    if not students:
        print("\nNo students records found.")
        return
    print("\n==========STUDENT RECORDS==========")

    for student in students:
        print(f"Name: {student['name']}")
        print(f"Math: {student['math']}")
        print(f"Science: {student['science']}")
        print(f"English: {student['english']}")
        print(f"Total: {student['total']}")
        print(f"Average: {student['average']:.2f}")
        print(f"Grade: {student['grade']}")
        print("-" * 30)


# Search for a student
def search_student():
    name = input("Enter student name to search: ").strip()

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent found:")
            print(f"Name: {student['name']}")
            return

    print("Student not found.")


# Calculate class statistics
def class_statistics():
    if not students:
        print("No recordss found")
        return
    averages = [s["average"] for s in students]

    class_average = sum(averages) / len(averages)

    best_student = max(students, key=lambda s: s["average"])
    worst_student = min(students, key=lambda s: s["average"])

    passed = sum(1 for s in students if s["grade"] != "F")

    print("\n==========CLASS STATISTICS==========")
    print(f"Total Students: {len(students)}")
    print(f"Class Average: {class_average:.2f}")
    print(
        f"Best Student: {best_student['name']} (Average: {best_student['average']:.2f})"
    )
    print(
        f"Worst Student: {worst_student['name']} (Average: {worst_student['average']:.2f})"
    )
    print(f"Students Passed: {passed}")
    print(f"Students Failed: {len(students) - passed}")


# Save students to CSV
def save_students_to_csv():
    with open(FILE_NAME, mode="w", newline="") as file:
        fieldnames = [
            "name",
            "math",
            "science",
            "english",
            "total",
            "average",
            "grade",
        ]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

    print(f"Students saved to {FILE_NAME} successfully.")


# Load students from CSV
def load_students_from_csv():
    if not os.path.exists(FILE_NAME):
        print(f"No existing records found in {FILE_NAME}.")
        return

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["math"] = float(row["math"])
            row["science"] = float(row["science"])
            row["english"] = float(row["english"])
            row["total"] = float(row["total"])
            row["average"] = float(row["average"])

            students.append(row)

    print(f"Students loaded from {FILE_NAME} successfully.")


# Main menu
def main_menu():

    while True:
        print("\n==========STUDENT MANAGEMENT SYSTEM==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Class Statistics")
        print("5. Save Students to CSV")
        print("6. Load Students from CSV")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            dispay_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            class_statistics()
        elif choice == "5":
            save_students_to_csv()
        elif choice == "6":
            load_students_from_csv()
        elif choice == "7":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")


# Run programe
if __name__ == "__main__":
    main_menu()
