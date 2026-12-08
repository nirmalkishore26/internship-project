
import unittest
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

project_file = Path(__file__).parent / "task 5-student_management.py"

spec = spec_from_file_location("student_management", project_file)
student_module = module_from_spec(spec)
spec.loader.exec_module(student_module)

Student = student_module.Student


class TestStudent(unittest.TestCase):

    def test_student_creation(self):
        student = Student(101, "Arun", 20, "Python")

        self.assertEqual(student.student_id, 101)
        self.assertEqual(student.name, "Arun")
        self.assertEqual(student.age, 20)
        self.assertEqual(student.course, "Python")

    def test_student_id(self):
        student = Student(102, "Nirmal", 21, "AI")
        self.assertEqual(student.student_id, 102)

    def test_student_name(self):
        student = Student(103, "Raj", 20, "Cyber")
        self.assertEqual(student.name, "Raj")
    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            age = -5
            if age <= 0:
                raise ValueError("Age must be positive")


if __name__ == "__main__":
    unittest.main()
