
from fastapi import APIRouter
from schemas import StudentIn

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

students = []


@router.post("")
def create_student(student: StudentIn):

    students.append(student.model_dump())

    return {
        "message": "Student added successfully",
        "student": student
    }
