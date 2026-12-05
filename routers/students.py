from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate, StudentResponse
from crud import students as students_crud

router = APIRouter(prefix="/students", tags=["Student"])


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(data: StudentCreate, db: Session = Depends(get_db)):
    try:
        return students_crud.create_student(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return students_crud.get_students(db)


@router.get("/{student_no}", response_model=StudentResponse)
def get_student(student_no: str, db: Session = Depends(get_db)):
    record = students_crud.get_student(db, student_no)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student record not found.")
    return record


@router.patch("/{student_no}", response_model=StudentResponse)
def update_student(student_no: str, data: StudentUpdate, db: Session = Depends(get_db)):
    try:
        record = students_crud.update_student(db, student_no, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student record not found.")
    return record


@router.delete("/{student_no}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_no: str, db: Session = Depends(get_db)):
    try:
        record = students_crud.delete_student(db, student_no)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student record not found.")
    return None
