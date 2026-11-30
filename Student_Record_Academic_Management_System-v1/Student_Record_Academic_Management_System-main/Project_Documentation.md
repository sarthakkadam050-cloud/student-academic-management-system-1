# Student Record and Academic Management System

## Python Programming – Unit 1

### Computational Thinking and Basic Program Development

---

# 1. Project Objective

The objective of this project is to design and develop the initial version of a **Student Record and Academic Management System** using a structured software development methodology.

The project follows the sequence of problem understanding, requirement analysis, algorithm development, flowchart design, pseudocode development, Python implementation, testing, debugging, documentation, and version control.

The emphasis is on applying computational thinking and basic programming concepts rather than developing a feature-rich application.

---

# 2. Problem Statement

Maintaining student academic records requires systematic management of information such as roll number, department, semester, subject marks, attendance, and grade calculation.

The **Student Record and Academic Management System** is designed to provide a simple method for managing these academic records. The system allows the user to add student information, display student records, search student details, calculate average marks, display grades, and exit the application.

The project provides a basic console-based solution for organizing student academic information and applying fundamental Python programming concepts.

---

# 3. Requirement Analysis

## 3.1 Functional Requirements

1. The system shall allow the user to add student information.
2. The system shall display student records.
3. The system shall allow the user to search student details.
4. The system shall calculate average marks.
5. The system shall display grades.
6. The system shall allow the user to exit the application.

## 3.2 Non-Functional Requirements

1. **Simplicity** – The system should remain simple.
2. **Ease of Use** – The system should be easy to use.
3. **Accuracy** – Student records and calculations should be accurate.
4. **Reliability** – The system should operate reliably.

---

# 4. Algorithm Design

## 4.1 Algorithm for Adding Student

1. Start.
2. Input the roll number.
3. Check whether the roll number already exists.
4. If the roll number already exists, display an error message and stop the current operation.
5. Input student name.
6. Input department.
7. Input semester.
8. Input marks for each subject.
9. Validate that each mark is within the allowed range.
10. Input attendance.
11. Validate that attendance is within the allowed range.
12. Calculate the average marks.
13. Calculate the grade.
14. Create the student record.
15. Add the record to the student list.
16. Display a success message.
17. Stop.

## 4.2 Algorithm for Searching Student

1. Start.
2. Input the roll number or student name to search.
3. Check the stored student records one by one.
4. Compare the search value with the roll number or student name.
5. If a matching record is found, display the student details.
6. Continue checking the records so that matching name results can be displayed.
7. If no matching record is found, display an appropriate message.
8. Stop.

## 4.3 Algorithm for Grade Calculation

1. Start.
2. Take the average marks.
3. Compare the average with the grade conditions used by the program.
4. Assign the corresponding grade.
5. Display or return the grade.
6. Stop.

## 4.4 Algorithm for Average Calculation

1. Start.
2. Take the marks of all subjects.
3. Add all subject marks.
4. Divide the total by the number of subjects.
5. Return the average.
6. Stop.

## 4.5 Algorithm for Displaying Student Records

1. Start.
2. Check whether student records are available.
3. If no records are available, display an appropriate message and stop.
4. Otherwise, select each stored student record.
5. Display the student's roll number, name, department, semester, attendance, subject marks, average, and grade.
6. Repeat until all records have been displayed.
7. Stop.

---

# 5. Flowchart Representation

The following flowchart representations describe the logic of the required operations. They correspond to the minimum flowcharts required for Add Student, Search Student, Grade Calculation, Display Menu, and Exit System.

## 5.1 Add Student

```text
[ START ]
    |
    v
Input Roll Number
    |
    v
< Roll Number Already Exists? >
      /              \
    Yes               No
     |                 |
     v                 v
Display Error     Input Name
     |                 |
     v                 v
   [ END ]       Input Department
                       |
                       v
                  Input Semester
                       |
                       v
                 Input Subject Marks
                       |
                       v
                < Marks Valid 0-100? >
                   /            \
                 No              Yes
                 |                 |
                 v                 v
            Display Error     Input Attendance
                 |                 |
                 v                 v
               [ END ]   < Attendance Valid 0-100? >
                              /             \
                            No               Yes
                            |                  |
                            v                  v
                       Display Error    Calculate Average
                            |                  |
                            v                  v
                          [ END ]       Calculate Grade
                                             |
                                             v
                                      Create Student Record
                                             |
                                             v
                                         Add Record
                                             |
                                             v
                                    Display Success Message
                                             |
                                             v
                                           [ END ]
```

## 5.2 Search Student

```text
[ START ]
    |
    v
Input Roll Number or Name
    |
    v
Search Student Records
    |
    v
< Matching Record Found? >
       /             \
     Yes              No
      |                 |
      v                 v
Display Student      Continue / Finish Search
Details                 |
      |                 |
      +--------+--------+
               |
               v
        < More Records? >
           /          \
         Yes           No
          |              |
          |              v
          |       Display No Match
          |       (when no result found)
          |              |
          +--------------+
                         |
                         v
                       [ END ]
```

## 5.3 Grade Calculation

```text
[ START ]
    |
    v
Take Average Marks
    |
    v
< Average >= 90? > ---- Yes ----> A+
    |
    No
    v
< Average >= 80? > ---- Yes ----> A
    |
    No
    v
< Average >= 70? > ---- Yes ----> B
    |
    No
    v
< Average >= 60? > ---- Yes ----> C
    |
    No
    v
< Average >= 50? > ---- Yes ----> D
    |
    No
    v
< Average >= 40? > ---- Yes ----> E
    |
    No
    v
    F
    |
    v
Display Grade
    |
    v
[ END ]
```

## 5.4 Display Menu

```text
[ START ]
    |
    v
Display Menu
    |
    v
Input Choice
    |
    v
< Choice = 1? > -- Yes --> Add Student
    |
    No
    v
< Choice = 2? > -- Yes --> Display Student Records
    |
    No
    v
< Choice = 3? > -- Yes --> Search Student
    |
    No
    v
< Choice = 4? > -- Yes --> Calculate Average and Grade
    |
    No
    v
< Choice = 5? > -- Yes --> Display Goodbye Message
    |                         |
    No                        v
    |                       [ END ]
    v
Display Invalid Choice
    |
    v
Display Menu Again
    |
    +-----------------------> back to Display Menu
```

## 5.5 Exit System

```text
[ START ]
    |
    v
Display Goodbye Message
    |
    v
[ END ]
```

---

# 6. Pseudocode

## 6.1 Main Program

```text
BEGIN StudentRecordSystem

    student_records <- empty list

    LOOP forever

        DISPLAY menu
        READ choice

        IF choice = 1 THEN
            CALL AddStudent

        ELSE IF choice = 2 THEN
            CALL DisplayRecords

        ELSE IF choice = 3 THEN
            CALL SearchStudent

        ELSE IF choice = 4 THEN
            CALL CalculateAverageAndGrade

        ELSE IF choice = 5 THEN
            DISPLAY goodbye message
            EXIT LOOP

        ELSE
            DISPLAY "Invalid choice"

        END IF

    END LOOP

END StudentRecordSystem
```

## 6.2 Add Student

```text
FUNCTION AddStudent

    READ roll number

    IF roll number already exists THEN
        DISPLAY error
        RETURN
    END IF

    READ student name
    READ department
    READ semester

    FOR each subject
        READ marks

        IF marks < 0 OR marks > 100 THEN
            DISPLAY error
            RETURN
        END IF
    END FOR

    READ attendance

    IF attendance < 0 OR attendance > 100 THEN
        DISPLAY error
        RETURN
    END IF

    average <- CalculateAverage(marks)
    grade <- CalculateGrade(average)

    CREATE student record
    ADD record to student_records

    DISPLAY success message
    DISPLAY average and grade

END FUNCTION
```

## 6.3 Search Student

```text
FUNCTION SearchStudent

    READ search keyword
    found <- FALSE

    FOR each student in student_records

        IF keyword matches roll number
           OR keyword appears in student name THEN

            found <- TRUE
            DISPLAY student details

        END IF

    END FOR

    IF found = FALSE THEN
        DISPLAY "No matching student found"
    END IF

END FUNCTION
```

## 6.4 Calculate Average

```text
FUNCTION CalculateAverage(marks)

    total <- SUM of all subject marks
    average <- total / number of subjects

    RETURN average

END FUNCTION
```

## 6.5 Calculate Grade

```text
FUNCTION CalculateGrade(average)

    IF average >= 90 THEN
        RETURN "A+"
    ELSE IF average >= 80 THEN
        RETURN "A"
    ELSE IF average >= 70 THEN
        RETURN "B"
    ELSE IF average >= 60 THEN
        RETURN "C"
    ELSE IF average >= 50 THEN
        RETURN "D"
    ELSE IF average >= 40 THEN
        RETURN "E"
    ELSE
        RETURN "F"
    END IF

END FUNCTION
```

## 6.6 Display Student Records

```text
FUNCTION DisplayRecords

    IF student_records is empty THEN
        DISPLAY "No student records available"
        RETURN
    END IF

    FOR each student record
        DISPLAY student information
        DISPLAY subject marks
        DISPLAY attendance
        DISPLAY average
        DISPLAY grade
    END FOR

END FUNCTION
```

## 6.7 Exit System

```text
FUNCTION ExitSystem

    DISPLAY goodbye message
    TERMINATE program

END FUNCTION
```

---

# 7. Basic Python Programs and Programming Concepts

The implementation demonstrates the basic Python concepts required for Unit 1.

## 7.1 Variables and Data Types

```python
student_name = "Rahul"
roll_number = 101
attendance = 92.0
is_registered = True
```

## 7.2 User Input and Output

```python
name = input("Enter Student Name: ")
print("Student Name:", name)
```

## 7.3 Conditional Statements

```python
if attendance >= 75:
    print("Attendance requirement satisfied")
else:
    print("Attendance requirement not satisfied")
```

## 7.4 Loops

```python
for mark in marks.values():
    print(mark)
```

## 7.5 Functions

```python
def calculate_average(marks):
    return sum(marks.values()) / len(marks)
```

## 7.6 Lists and Dictionaries

```python
students = []

student = {
    "roll_no": "101",
    "name": "Rahul"
}

students.append(student)
```

## 7.7 Menu-Driven Programming

```python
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
        break
```

---

# 8. Python Implementation

The final prototype is a console-based menu-driven Python program that combines the basic programming concepts demonstrated above.

## 8.1 Python Source Code

```python
"""
Student Record and Academic Management System
Python Programming - Unit 1
Computational Thinking and Basic Program Development
"""

# Store all student records
students = []


def calculate_average(marks):
    """Calculate and return the average marks."""
    total = sum(marks.values())
    return total / len(marks)


def calculate_grade(average):
    """Calculate and return the grade."""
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


def add_student():
    """Add a new student record."""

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

    subjects = [
        "Python",
        "Mathematics",
        "Physics",
        "Chemistry",
        "Engineering Graphics"
    ]

    marks = {}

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

    average = calculate_average(marks)
    grade = calculate_grade(average)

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


def display_students():
    """Display all student records."""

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


def search_student():
    """Search for a student by roll number or name."""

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


def calculate_average_and_grade():
    """Display average marks and grade of a student."""

    print("\n--- Average Marks and Grade ---")

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print(f"Student Name : {student['name']}")
            print(f"Average Marks: {student['average']:.2f}")
            print(f"Grade        : {student['grade']}")
            return

    print("Error: Roll number not found.")


def display_menu():
    """Display the main menu."""

    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Student Records")
    print("3. Search Student")
    print("4. Calculate Average Marks and Display Grade")
    print("5. Exit")


def main():
    """Main program loop."""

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


if __name__ == "__main__":
    main()
```

---

# 9. Testing and Debugging Report

The program was tested using normal inputs, invalid inputs, boundary values, search operations, calculations, and menu operations.

## 9.1 Test Cases

| No. | Test Action | Input | Expected Result | Actual Result | Status |
|---:|---|---|---|---|:---:|
| 1 | Add student | Valid student details | Student record added | Student record added successfully | Pass |
| 2 | Add duplicate student | Existing roll number | Duplicate rejected | Duplicate rejected | Pass |
| 3 | Valid marks | Value between 0–100 | Marks accepted | Marks accepted | Pass |
| 4 | Marks boundary | 0 | Accepted | Accepted | Pass |
| 5 | Marks boundary | 100 | Accepted | Accepted | Pass |
| 6 | Invalid marks | -5 / 105 | Error displayed | Error displayed | Pass |
| 7 | Non-numeric marks | abc | Error displayed | Error displayed | Pass |
| 8 | Valid attendance | 92 | Attendance accepted | Attendance accepted | Pass |
| 9 | Invalid attendance | 105 | Error displayed | Error displayed | Pass |
| 10 | Search existing student | Roll No. 101 | Student displayed | Student displayed | Pass |
| 11 | Search by name | Rahul | Matching record displayed | Matching record displayed | Pass |
| 12 | Search unavailable student | Unknown name | No matching record | No matching record displayed | Pass |
| 13 | Average calculation | 80, 90, 70, 80, 80 | Average = 80 | Average = 80.00 | Pass |
| 14 | Grade calculation | Average = 80 | Grade A | Grade A displayed | Pass |
| 15 | Invalid menu choice | 9 | Invalid choice message | Invalid choice message displayed | Pass |
| 16 | Exit application | Choice 5 | Program terminates | Program terminated successfully | Pass |

## 9.2 Dry Run

Example student:

```text
Roll Number: 101
Name: Rahul
Department: AI/ML
Semester: 1

Python: 80
Mathematics: 90
Physics: 70
Chemistry: 80
Engineering Graphics: 80

Attendance: 92%
```

Total marks:

```text
80 + 90 + 70 + 80 + 80 = 400
```

Average:

```text
400 / 5 = 80
```

Grade:

```text
80 = A
```

## 9.3 Logical Testing

The following operations were checked:

- Duplicate roll numbers are rejected.
- Valid marks are accepted.
- Invalid marks are rejected.
- Valid attendance is accepted.
- Invalid attendance is rejected.
- Existing students can be searched.
- Non-existing students are handled.
- Average marks are calculated.
- Grades are displayed.
- Invalid menu choices are handled.
- The application exits safely.

## 9.4 Boundary Testing

```text
Marks = 0       -> Valid
Marks = 100     -> Valid
Marks = -1      -> Invalid
Marks = 101     -> Invalid

Attendance = 0   -> Valid
Attendance = 100 -> Valid
Attendance = -1  -> Invalid
Attendance = 101 -> Invalid
```

## 9.5 Error Correction

Input validation was included to handle incorrect marks, attendance, duplicate roll numbers, non-numeric input, and invalid menu selections.

---

# 10. Screenshots

The following screenshots were captured from the actual program execution and are included as evidence of the working prototype.

## 10.1 Main Menu

![Main Menu](screenshots/main_menu.png)

## 10.2 Adding a Student

![Adding Student](screenshots/add_student.png)

## 10.3 Displaying Student Records

![Student Records](screenshots/display_records.png)

## 10.4 Searching for a Student

![Search Student](screenshots/search_student.png)

## 10.5 Average and Grade Calculation

![Average and Grade](screenshots/average_grade.png)

---

# 11. Project Folder Structure

```text
Student_Record_Academic_Management_System/
│
├── student_record_system.py
├── problem_statement.md
├── requirements.md
├── algorithms.md
├── Project_Documentation.md
├── README.md
│
├── flowcharts/
│   ├── add_student.txt
│   ├── display_menu.txt
│   ├── exit_system.txt
│   ├── grade_calculation.txt
│   └── search_student.txt
│
└── screenshots/
    ├── main_menu.png
    ├── add_student.png
    ├── display_records.png
    ├── search_student.png
    └── average_grade.png
```

---

# 12. GitHub Repository and Version Control

Git and GitHub are used to maintain the project and track changes as the project is developed.

## 12.1 Git Commands Used

```bash
git init
git add .
git commit -m "Initial commit: Student Record and Academic Management System"
git branch -M main
git remote add origin https://github.com/Sarthak-Yelwande/Student_Record_Academic_Management_System.git
git push -u origin main
```

## 12.2 Repository Contents

The GitHub repository contains:

- Source code
- Project documentation
- Requirement and algorithm files
- Flowchart files
- Screenshots
- README file

## 12.3 Repository URL

https://github.com/Sarthak-Yelwande/Student_Record_Academic_Management_System

---

# 13. Unit Reflection Report

This project provided an opportunity to apply computational thinking and basic programming concepts to a practical problem.

The development process started with understanding the academic record management problem and identifying the information required by the system. Requirement analysis was then performed to identify the functional and non-functional requirements.

Algorithms, flowcharts, and pseudocode were prepared before implementation. The Python program was then developed as a console-based menu-driven application.

Testing and debugging were performed using normal inputs, invalid inputs, and boundary values to verify the behaviour of the program.

The project also provided experience in organizing project files, preparing technical documentation, and using Git and GitHub for version control.

Overall, the project demonstrates the structured software development methodology and basic programming concepts covered in Unit 1.

---

# 14. Conclusion

The Student Record and Academic Management System demonstrates a structured basic software development process, beginning with problem understanding and requirement analysis and continuing through algorithm design, flowchart representation, pseudocode, Python implementation, testing, documentation, and version control.

The completed prototype provides the required basic operations for managing student academic records through a simple console-based interface.
