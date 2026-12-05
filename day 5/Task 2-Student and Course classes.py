class Course:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        student.courses.append(self)


class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def enroll(self, course):
        course.add_student(self)

    def show_courses(self):
        print(self.name, "enrolled in:")

        for course in self.courses:
            print(course.name)


course1 = Course("Python")
course2 = Course("Mathematics")

student1 = Student("Asha")

student1.enroll(course1)
student1.enroll(course2)

student1.show_courses()