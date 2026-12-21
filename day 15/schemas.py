
from pydantic import BaseModel, ConfigDict
from typing import Optional

# -------- COURSE SCHEMAS --------

class CourseCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CourseResponse(CourseCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

# -------- STUDENT SCHEMAS --------

class StudentCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
    course_id: Optional[int] = None

class StudentUpdate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
    course_id: Optional[int] = None

class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

# -------- CHAT SESSION SCHEMAS --------

class ChatSessionCreate(BaseModel):
    title: str

class ChatSessionResponse(ChatSessionCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

# -------- MESSAGE SCHEMAS --------

class MessageCreate(BaseModel):
    content: str

class MessageResponse(MessageCreate):
    id: int
    session_id: int

    model_config = ConfigDict(from_attributes=True)