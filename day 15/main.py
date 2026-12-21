
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

import models
import schemas
import crud

from database import Base, engine, get_db

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Day 15 SQLAlchemy CRUD API")


# ========== COURSES API ==========

@app.post("/courses", response_model=schemas.CourseResponse, status_code=201)
def create_course(data: schemas.CourseCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_course(db, data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Course already exists")


@app.get("/courses", response_model=list[schemas.CourseResponse])
def list_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@app.get("/courses/{course_id}", response_model=schemas.CourseResponse)
def read_course(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)

    if not course:
        raise HTTPException(404, "Course not found")

    return course


@app.put("/courses/{course_id}", response_model=schemas.CourseResponse)
def update_course(course_id: int, data: schemas.CourseCreate,
                  db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)

    if not course:
        raise HTTPException(404, "Course not found")

    try:
        return crud.update_course(db, course, data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Course already exists")


@app.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)

    if not course:
        raise HTTPException(404, "Course not found")

    crud.delete_course(db, course)


# ========== STUDENTS API ==========

@app.post("/students", response_model=schemas.StudentResponse, status_code=201)
def create_student(data: schemas.StudentCreate, db: Session = Depends(get_db)):
    try:
        if data.course_id is not None:
            course = crud.get_course(db, data.course_id)

            if not course:
                raise HTTPException(404, "Course not found")

        return crud.create_student(db, data)

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Email already exists")


@app.get("/students", response_model=list[schemas.StudentResponse])
def list_students(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    search: str = "",
    sort: str = "id",
    db: Session = Depends(get_db)
):
    return crud.get_students(
        db,
        skip=skip,
        limit=limit,
        search=search,
        sort=sort
    )


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(404, "Student not found")

    return student


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, data: schemas.StudentUpdate,
                   db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(404, "Student not found")

    if data.course_id is not None:
        if not crud.get_course(db, data.course_id):
            raise HTTPException(404, "Course not found")

    try:
        return crud.update_student(db, student, data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Email already exists")


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(404, "Student not found")

    crud.delete_student(db, student)


# ========== CHAT SESSION API ==========

@app.post("/sessions", response_model=schemas.ChatSessionResponse, status_code=201)
def create_session(data: schemas.ChatSessionCreate,
                   db: Session = Depends(get_db)):
    return crud.create_chat_session(db, data)


@app.get("/sessions", response_model=list[schemas.ChatSessionResponse])
def list_sessions(db: Session = Depends(get_db)):
    return crud.get_chat_sessions(db)


@app.get("/sessions/{session_id}", response_model=schemas.ChatSessionResponse)
def read_session(session_id: int, db: Session = Depends(get_db)):
    session = crud.get_chat_session(db, session_id)

    if not session:
        raise HTTPException(404, "Session not found")

    return session


# ========== MESSAGES API ==========

@app.post("/sessions/{session_id}/messages",
          response_model=schemas.MessageResponse, status_code=201)
def create_session_message(
    session_id: int,
    data: schemas.MessageCreate,
    db: Session = Depends(get_db)
):
    session = crud.get_chat_session(db, session_id)

    if not session:
        raise HTTPException(404, "Session not found")

    return crud.create_message(db, session_id, data)


@app.get("/sessions/{session_id}/messages",
         response_model=list[schemas.MessageResponse])
def list_session_messages(
    session_id: int,
    db: Session = Depends(get_db)
):
    session = crud.get_chat_session(db, session_id)

    if not session:
        raise HTTPException(404, "Session not found")

    return crud.get_messages(db, session_id)
