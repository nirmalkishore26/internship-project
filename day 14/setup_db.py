
import sqlite3

conn = sqlite3.connect("school.db")

conn.execute("PRAGMA foreign_keys = ON")

conn.executescript("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    credits INTEGER DEFAULT 3
);

CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    grade TEXT DEFAULT 'Pending',
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(course_id) REFERENCES courses(course_id),
    UNIQUE(student_id, course_id)
);
""")

students = [
    ("Asha", "asha@gmail.com"),
    ("Rahul", "rahul@gmail.com"),
    ("Priya", "priya@gmail.com"),
    ("Arjun", "arjun@gmail.com"),
    ("Meera", "meera@gmail.com"),
    ("Vikram", "vikram@gmail.com"),
    ("Ananya", "ananya@gmail.com"),
    ("Karan", "karan@gmail.com"),
    ("Divya", "divya@gmail.com"),
    ("Rohan", "rohan@gmail.com"),
    ("Neha", "neha@gmail.com"),
    ("Sanjay", "sanjay@gmail.com"),
    ("Ishita", "ishita@gmail.com"),
    ("Manav", "manav@gmail.com"),
    ("Pooja", "pooja@gmail.com"),
    ("Aditya", "aditya@gmail.com"),
    ("Kavya", "kavya@gmail.com"),
    ("Nikhil", "nikhil@gmail.com"),
    ("Tara", "tara@gmail.com"),
    ("Yash", "yash@gmail.com")
]

conn.executemany(
    "INSERT INTO students(name, email) VALUES (?, ?)",
    students
)

courses = [
    ("Python", 3),
    ("SQL", 4),
    ("Data Analytics", 3),
    ("Web Development", 4),
    ("AI Basics", 3)
]

conn.executemany(
    "INSERT INTO courses(title, credits) VALUES (?, ?)",
    courses
)

enrollments = [
    (1, 1, "A"),
    (1, 2, "B"),
    (2, 1, "B"),
    (2, 3, "A"),
    (3, 2, "A"),
    (3, 3, "A"),
    (4, 1, "C"),
    (5, 4, "B"),
    (6, 5, "A"),
    (7, 2, "B"),
    (8, 3, "A"),
    (9, 4, "A"),
    (10, 1, "B"),
    (11, 5, "A"),
    (12, 2, "C")
]

conn.executemany(
    """INSERT INTO enrollments
    (student_id, course_id, grade)
    VALUES (?, ?, ?)""",
    enrollments
)

conn.commit()
conn.close()

print("Database created successfully!")
