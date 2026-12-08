import json
import logging

class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


students = []
logging.basicConfig(
    filename="day 7/student.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logging.info("Student Management System started")


def add_student():
    try:
        student_id = int(input("Enter student ID: "))
        name = input("Enter student name: ").strip()
        age = int(input("Enter student age: "))
        course = input("Enter student course: ").strip()

        if student_id <= 0:
            print("Student ID must be positive!")
            return

        if not name:
            print("Name cannot be empty!")
            return

        if age <= 0:
            print("Age must be positive!")
            return

        if not course:
            print("Course cannot be empty!")
            return

        for student in students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        student = Student(student_id, name, age, course)
        students.append(student)

        print("Student added successfully!")
        logging.info("Student added: %s", student.name)
        save_students()

    except ValueError:
        print("Invalid input! ID and age must be numbers.")



def save_students():
    data = []

    for student in students:
        data.append({
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "course": student.course
        })

    with open("day 7/students.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Students saved successfully!")



def load_students():
    try:
        with open("day 7/students.json", "r") as file:
            data = json.load(file)

        students.clear()

        for item in data:
            student = Student(
                item["student_id"],
                item["name"],
                item["age"],
                item["course"]
            )

            students.append(student)

        print("Students loaded successfully!")

    except FileNotFoundError:
        print("Student file not found!")

    except json.JSONDecodeError:
        print("Student JSON file is empty or invalid!")

#add_student()


def view_students():
    if not students:
        print("No students found!")
        return

    for student in students:
        print("----------------")
        student.display()


def search_student():
    search_id = int(input("Enter student ID to search: "))

    for student in students:
        if student.student_id == search_id:
            print("Student found!")
            student.display()
            return

    print("Student not found!")
   # add_student()
#view_students()
#search_student()

def update_student():
    update_id = int(input("Enter student ID to update: "))

    for student in students:
        if student.student_id == update_id:
            print("Student found!")

            student.name = input("Enter new name: ")
            student.age = int(input("Enter new age: "))
            student.course = input("Enter new course: ")

            print("Student updated successfully!")
            logging.info("Student updated: %s", student.name)
            save_students()
            return

    print("Student not found!")

#update_student()

def delete_student():
    delete_id = int(input("Enter student ID to delete: "))

    for student in students:
        if student.student_id == delete_id:
           students.remove(student)
           print("Student deleted successfully!")
           logging.info("Student deleted: %s", student.name)
           save_students()
           return

    print("Student not found!")


def main():
    load_students()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you! Exiting program.")
            break

        else:
            print("Invalid choice! Please enter 1 to 6.")

if __name__ == "__main__":
    main()
