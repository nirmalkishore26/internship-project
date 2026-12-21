
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship

from database import Base


# ---------------- COURSES TABLE ----------------

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(250))

    students = relationship(
        "Student",
        back_populates="course"
    )


# ---------------- STUDENTS TABLE ----------------

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    age = Column(Integer)

    course_id = Column(
        Integer,
        ForeignKey("courses.id")
    )

    course = relationship(
        "Course",
        back_populates="students"
    )


# ---------------- CHAT SESSION TABLE ----------------

class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)

    messages = relationship(
        "Message",
        back_populates="session",
        cascade="all, delete-orphan"
    )


# ---------------- MESSAGE TABLE ----------------

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)

    session_id = Column(
        Integer,
        ForeignKey("chat_sessions.id"),
        nullable=False
    )

    session = relationship(
        "ChatSession",
        back_populates="messages"
    )
