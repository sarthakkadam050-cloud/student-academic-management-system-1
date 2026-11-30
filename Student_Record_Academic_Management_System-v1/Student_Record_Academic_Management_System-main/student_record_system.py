"""
Student Record and Academic Management System
Python Programming - Unit 1
Computational Thinking and Basic Program Development
"""

# Store all student records
students = []


# ------------------------------------------------------------
# Calculate Average
# ------------------------------------------------------------
def calculate_average(marks):
    total = sum(marks.values())
    return total / len(marks)


# ------------------------------------------------------------
# Calculate Grade
# ------------------------------------------------------------
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    else:
        return "F"


# ------------------------------------------------------------
# Add Student
# ------------------------------------------------------------
def add_student():
    print("\n--- Add Student ---")

    roll_no = input("Enter Roll Number: ").strip()

    # Check duplicate roll number
    for student in students:
        if student["roll_no"] == roll_no:
            print("Error: Roll number already exists.")
            return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()
    semester = input("Enter Semester: ").strip()

    # Subjects used for this Unit 1 prototype
    subjects = [
        "Python",
        "Mathematics",
        "Physics",
        "Chemistry",
        "Engineering Graphics"
    ]

    marks = {}

    # Enter marks
    for subject in subjects:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))

            if mark < 0 or mark > 100:
                print("Error: Marks must be between 0 and 100.")
                return

            marks[subject] = mark

        except ValueError:
            print("Error: Please enter a valid number.")
            return

    # Enter attendance
    try:
        attendance = float(
            input("Enter Attendance Percentage (0-100): ")
        )

        if attendance < 0 or attendance > 100:
            print("Error: Attendance must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    # Calculate result
    average = calculate_average(marks)
    grade = calculate_grade(average)

    # Create student record
    student = {
        "roll_no": roll_no,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print("\nStudent added successfully.")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


# ------------------------------------------------------------
# Display All Students
# ------------------------------------------------------------
def display_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print("-" * 60)
        print(f"Roll Number : {student['roll_no']}")
        print(f"Name        : {student['name']}")
        print(f"Department  : {student['department']}")
        print(f"Semester    : {student['semester']}")
        print(f"Attendance  : {student['attendance']:.2f}%")

        print("Marks:")
        for subject, mark in student["marks"].items():
            print(f"  {subject:<22}: {mark:.2f}")

        print(f"Average     : {student['average']:.2f}")
        print(f"Grade       : {student['grade']}")


# ------------------------------------------------------------
# Search Student
# ------------------------------------------------------------
def search_student():
    print("\n--- Search Student ---")

    keyword = input(
        "Enter Roll Number or Student Name: "
    ).strip().lower()

    found = False

    for student in students:
        if (
            keyword == student["roll_no"].lower()
            or keyword in student["name"].lower()
        ):
            found = True

            print("-" * 60)
            print(f"Roll Number : {student['roll_no']}")
            print(f"Name        : {student['name']}")
            print(f"Department  : {student['department']}")
            print(f"Semester    : {student['semester']}")
            print(f"Attendance  : {student['attendance']:.2f}%")
            print(f"Average     : {student['average']:.2f}")
            print(f"Grade       : {student['grade']}")

    if not found:
        print("No matching student found.")


# ------------------------------------------------------------
# Display Average and Grade
# ------------------------------------------------------------
def calculate_average_and_grade():
    print("\n--- Average Marks and Grade ---")

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print(f"Student Name : {student['name']}")
            print(f"Average Marks: {student['average']:.2f}")
            print(f"Grade        : {student['grade']}")
            return

    print("Error: Roll number not found.")


# ------------------------------------------------------------
# Display Menu
# ------------------------------------------------------------
def display_menu():
    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Student Records")
    print("3. Search Student")
    print("4. Calculate Average Marks and Display Grade")
    print("5. Exit")


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------
def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            calculate_average_and_grade()

        elif choice == "5":
            print(
                "Thank you for using the Student Record "
                "and Academic Management System. Goodbye!"
            )
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


# Program starts here
if __name__ == "__main__":
    main()