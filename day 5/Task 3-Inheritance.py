class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print("I am a person")


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def describe(self):
        print(
            f"Student: {self.name}, "
            f"Age: {self.age}, ID: {self.student_id}"
        )


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def describe(self):
        print(
            f"Teacher: {self.name}, "
            f"Age: {self.age}, Subject: {self.subject}"
        )


student = Student("Asha", 20, "S101")
teacher = Teacher("Ravi", 35, "Python")

student.describe()
teacher.describe()