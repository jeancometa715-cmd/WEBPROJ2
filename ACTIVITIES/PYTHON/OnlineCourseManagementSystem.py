
import json
import os

FILE_NAME = "courses.json"

def load_courses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_courses():
    with open(FILE_NAME, "w") as file:
        json.dump(courses, file, indent=4)

courses = load_courses()

def add_course():
    print("\n===== ADD NEW COURSE =====")

    course_name = input("Enter course name: ").strip()
    instructor = input("Enter instructor name: ").strip()
    duration = input("Enter course duration: ").strip()

    if not course_name or not instructor or not duration:
        print("All fields are required.")
        return

    course = {
        "name": course_name,
        "instructor": instructor,
        "duration": duration,
        "students": []
    }

    courses.append(course)
    save_courses()

    print("Course added successfully!")

def view_courses():
    print("\n===== AVAILABLE COURSES =====")

    if not courses:
        print("No courses available.")
        return

    for index, course in enumerate(courses, start=1):
        print(f"\nCourse #{index}")
        print(f"Name: {course['name']}")
        print(f"Instructor: {course['instructor']}")
        print(f"Duration: {course['duration']}")
        print(f"Enrolled Students: {len(course['students'])}")

def enroll_student():
    view_courses()

    if not courses:
        return

    try:
        number = int(input("\nEnter course number: "))

        if number < 1 or number > len(courses):
            print("Invalid course number.")
            return

        student_name = input("Enter student name: ").strip()

        if not student_name:
            print("Student name cannot be empty.")
            return

        students = courses[number - 1]["students"]

        if student_name.lower() in [s.lower() for s in students]:
            print("Student is already enrolled.")
            return

        students.append(student_name)
        save_courses()

        print(f"{student_name} enrolled successfully!")

    except ValueError:
        print("Please enter a valid number.")

def search_course():
    search = input("\nEnter course name to search: ").strip().lower()

    found = False

    for course in courses:
        if search in course["name"].lower():
            print(f"\nCourse: {course['name']}")
            print(f"Instructor: {course['instructor']}")
            print(f"Duration: {course['duration']}")
            found = True

    if not found:
        print("Course not found.")

def delete_course():
    view_courses()

    if not courses:
        return

    try:
        number = int(input("\nEnter course number to delete: "))

        if 1 <= number <= len(courses):
            deleted = courses.pop(number - 1)
            save_courses()
            print(f"{deleted['name']} deleted successfully!")
        else:
            print("Invalid course number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== ONLINE COURSE MANAGEMENT SYSTEM =====")
        print("1. Add Course")
        print("2. View Courses")
        print("3. Enroll Student")
        print("4. Search Course")
        print("5. Delete Course")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_course()
        elif choice == "2":
            view_courses()
        elif choice == "3":
            enroll_student()
        elif choice == "4":
            search_course()
        elif choice == "5":
            delete_course()
        elif choice == "6":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
