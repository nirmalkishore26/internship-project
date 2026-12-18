
import sqlite3
import os

class StudentRepository:

    # CREATE - Add a student
    def add_student(self, name, email):
        conn = sqlite3.connect(
            os.path.join(os.path.dirname(__file__), "school.db")
        )

        conn.execute(
            "INSERT INTO students(name, email) VALUES (?, ?)",
            (name, email)
        )

        conn.commit()
        conn.close()

        print("Student added successfully!")

    # READ - Display students
    def get_students(self):
        conn = sqlite3.connect(
            os.path.join(os.path.dirname(__file__), "school.db")
        )

        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

        conn.close()

        return students

    # UPDATE - Update student email
    def update_student(self, student_id, email):
        conn = sqlite3.connect(
            os.path.join(os.path.dirname(__file__), "school.db")
        )

        conn.execute(
            "UPDATE students SET email = ? WHERE student_id = ?",
            (email, student_id)
        )

        conn.commit()
        conn.close()

        print("Student updated successfully!")

    # DELETE - Delete a student
    def delete_student(self, student_id):
        conn = sqlite3.connect(
            os.path.join(os.path.dirname(__file__), "school.db")
        )

        conn.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        conn.commit()
        conn.close()

        print("Student deleted successfully!")


repo = StudentRepository()

repo.add_student("John", "john@gmail.com")

print(repo.get_students())

repo.update_student(21, "john_new@gmail.com")

repo.delete_student(21)
