
from sqlalchemy.orm import Session
from sqlalchemy import or_

import models
import schemas


# ========== COURSES CRUD ==========

def create_course(db: Session, data: schemas.CourseCreate):
    course = models.Course(**data.model_dump())

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


def get_courses(db: Session):
    return db.query(models.Course).all()


def get_course(db: Session, course_id: int):
    return db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()


def update_course(db: Session, course, data):
    for key, value in data.model_dump().items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course):
    db.delete(course)
    db.commit()


# ========== STUDENTS CRUD ==========

def create_student(db: Session, data: schemas.StudentCreate):
    student = models.Student(**data.model_dump())

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_students(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: str = "",
    sort: str = "id"
):
    query = db.query(models.Student)

    # Search by name or email
    if search:
        query = query.filter(
            or_(
                models.Student.name.ilike(f"%{search}%"),
                models.Student.email.ilike(f"%{search}%")
            )
        )

    # Sorting
    allowed_sort = {
        "id": models.Student.id,
        "name": models.Student.name,
        "age": models.Student.age
    }

    if sort not in allowed_sort:
        sort = "id"

    query = query.order_by(allowed_sort[sort])

    # Pagination
    return query.offset(skip).limit(limit).all()


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()


def update_student(db: Session, student, data):
    for key, value in data.model_dump().items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


def delete_student(db: Session, student):
    db.delete(student)
    db.commit()


# ========== CHAT SESSION CRUD ==========

def create_chat_session(db: Session, data):
    session = models.ChatSession(**data.model_dump())

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_chat_sessions(db: Session):
    return db.query(models.ChatSession).all()


def get_chat_session(db: Session, session_id: int):
    return db.query(models.ChatSession).filter(
        models.ChatSession.id == session_id
    ).first()


# ========== MESSAGE CRUD ==========

def create_message(db: Session, session_id: int, data):
    message = models.Message(
        content=data.content,
        session_id=session_id
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def get_messages(db: Session, session_id: int):
    return db.query(models.Message).filter(
        models.Message.session_id == session_id
    ).all()
