
import csv
from pathlib import Path
from fastapi import APIRouter, HTTPException

router = APIRouter()

CSV_FILE = Path(__file__).resolve().parent.parent / "clean.csv"

def load_students():
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)


@router.get("/students", tags=["Students"])
def get_students(dept: str = None, min_marks: int = None):

    students = load_students()

    if dept:
        students = [
            s for s in students
            if s["dept"].strip().lower() == dept.strip().lower()
        ]

    if min_marks is not None:
        students = [
            s for s in students
            if int(s["marks"]) >= min_marks
        ]

    return students


@router.get("/students/{student_id}", tags=["Students"])
def get_student(student_id: int):

    students = load_students()

    for student in students:
        if int(student["id"]) == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
