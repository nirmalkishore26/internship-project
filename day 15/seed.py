
from database import SessionLocal, Base, engine
import models

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    # ---------- COURSES ----------
    python_course = db.query(models.Course).filter_by(
        name="Python Programming"
    ).first()

    if not python_course:
        python_course = models.Course(
            name="Python Programming",
            description="Python fundamentals and backend development"
        )
        db.add(python_course)

    db.commit()
    db.refresh(python_course)

    ai_course = db.query(models.Course).filter_by(
        name="Artificial Intelligence"
    ).first()

    if not ai_course:
        ai_course = models.Course(
            name="Artificial Intelligence",
            description="Machine learning and AI fundamentals"
        )
        db.add(ai_course)

    db.commit()
    db.refresh(ai_course)

    # ---------- STUDENTS ----------
    students = [
        {
            "name": "Rahul",
            "email": "rahul@example.com",
            "age": 21,
            "course_id": python_course.id
        },
        {
            "name": "Priya",
            "email": "priya@example.com",
            "age": 22,
            "course_id": ai_course.id
        },
        {
            "name": "Arun",
            "email": "arun@example.com",
            "age": 20,
            "course_id": python_course.id
        }
    ]

    for student_data in students:
        existing = db.query(models.Student).filter_by(
            email=student_data["email"]
        ).first()

        if not existing:
            db.add(models.Student(**student_data))

    db.commit()

    # ---------- CHAT SESSION ----------
    chat = db.query(models.ChatSession).filter_by(
        title="Python Learning Chat"
    ).first()

    if not chat:
        chat = models.ChatSession(title="Python Learning Chat")
        db.add(chat)
        db.commit()
        db.refresh(chat)

    # ---------- MESSAGES ----------
    messages = [
        "What is Python?",
        "Python is a high-level programming language.",
        "How do I learn FastAPI?"
    ]

    for content in messages:
        existing = db.query(models.Message).filter_by(
            session_id=chat.id,
            content=content
        ).first()

        if not existing:
            db.add(models.Message(
                content=content,
                session_id=chat.id
            ))

    db.commit()

    print("Seed data inserted successfully!")
    print("Courses: Python Programming, Artificial Intelligence")
    print("Students: Rahul, Priya, Arun")
    print("Chat session and messages created!")

except Exception as e:
    db.rollback()
    print("Error inserting seed data:", e)

finally:
    db.close()
