# Smart Attendance Tracker

import csv
import os
from datetime import datetime

FILE_NAME = "attendance_data.csv"


class InvalidRollNumberError(Exception):
    pass


class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name


class Course:
    def __init__(self, course_code, course_name):
        self.course_code = course_code
        self.course_name = course_name


students = {}
courses = {}
attendance = {}


def create_file():

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Course Code", "Date", "Status"])


def add_student():
    roll_no = input("Enter roll number: ").strip()
    name = input("Enter student name: ").strip()

    if roll_no == "" or name == "":
        print("Roll number and name cannot be empty.")
        return

    students[roll_no] = Student(roll_no, name)
    attendance.setdefault(roll_no, [])
    print("Student added successfully.")


def add_course():
    code = input("Enter course code: ").strip().upper()
    name = input("Enter course name: ").strip()

    if code == "" or name == "":
        print("Course code and name cannot be empty.")
        return

    courses[code] = Course(code, name)
    print("Course added successfully.")


def mark_attendance():
    roll_no = input("Enter student roll number: ").strip()

    try:
        if roll_no not in students:
            raise InvalidRollNumberError("Student roll number not found.")

        if len(courses) == 0:
            print("Please add a course first.")
            return

        print("\nAvailable courses:")
        for code, course in courses.items():
            print(code, "-", course.course_name)

        code = input("Enter course code: ").strip().upper()
        if code not in courses:
            print("Course not found.")
            return

        date = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return

        status = input("Enter P for Present or A for Absent: ").strip().upper()
        if status not in ["P", "A"]:
            print("Please enter only P or A.")
            return

        record = [code, date, status]
        attendance.setdefault(roll_no, []).append(record)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll_no, code, date, status])

        print("Attendance marked successfully.")

    except InvalidRollNumberError as error:
        print(error)


def load_attendance():
    
    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip heading row

        for row in reader:
            if len(row) == 4:
                roll_no, code, date, status = row
                attendance.setdefault(roll_no, []).append([code, date, status])


def show_attendance():
    roll_no = input("Enter student roll number: ").strip()

    if roll_no not in students:
        print("Student not found. Add the student first.")
        return

    records = attendance.get(roll_no, [])
    print("\nAttendance for", students[roll_no].name)

    if not records:
        print("No attendance records found.")
        return

    for record in records:
        print("Course:", record[0], "| Date:", record[1], "| Status:", record[2])


def show_percentage():
    roll_no = input("Enter student roll number: ").strip()

    if roll_no not in students:
        print("Student not found.")
        return

    records = attendance.get(roll_no, [])
    total = len(records)
    present = 0

    for record in records:
        if record[2] == "P":
            present += 1

    if total == 0:
        print("No attendance records found.")
    else:
        percentage = (present / total) * 100
        print("Student:", students[roll_no].name)
        print("Attendance percentage:", round(percentage, 2), "%")


def show_defaulters():
    print("\nStudents with attendance below 75%:")
    found = False

    for roll_no, student in students.items():
        records = attendance.get(roll_no, [])
        total = len(records)

        if total > 0:
            present = 0
            for record in records:
                if record[2] == "P":
                    present += 1

            percentage = (present / total) * 100
            if percentage < 75:
                print(student.name, "-", roll_no, "-", round(percentage, 2), "%")
                found = True

    if not found:
        print("No defaulters found.")


def show_students_and_courses():
    print("\nSTUDENTS")
    if not students:
        print("No students added.")
    else:
        for student in students.values():
            print(student.roll_no, "-", student.name)

    print("\nCOURSES")
    if not courses:
        print("No courses added.")
    else:
        for course in courses.values():
            print(course.course_code, "-", course.course_name)


def main():
    create_file()
    load_attendance()

    while True:
        print("\n===== SMART ATTENDANCE TRACKER =====")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Mark Attendance")
        print("4. View Attendance")
        print("5. Check Attendance Percentage")
        print("6. Show Defaulter List")
        print("7. Show Students and Courses")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            add_course()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            show_attendance()
        elif choice == "5":
            show_percentage()
        elif choice == "6":
            show_defaulters()
        elif choice == "7":
            show_students_and_courses()
        elif choice == "8":
            print("Thank you for using Smart Attendance Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()