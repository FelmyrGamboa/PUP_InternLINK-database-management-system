from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import FacultyCreate, FacultyUpdate, FacultyResponse
from crud import faculties as faculties_crud

router = APIRouter(prefix="/faculties", tags=["Faculty"])


@router.post("/", response_model=FacultyResponse, status_code=status.HTTP_201_CREATED)
def create_faculty(data: FacultyCreate, db: Session = Depends(get_db)):
    try:
        return faculties_crud.create_faculty(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[FacultyResponse])
def get_faculties(db: Session = Depends(get_db)):
    return faculties_crud.get_faculties(db)


@router.get("/{faculty_no}", response_model=FacultyResponse)
def get_faculty(faculty_no: str, db: Session = Depends(get_db)):
    record = faculties_crud.get_faculty(db, faculty_no)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Faculty record not found.")
    return record


@router.patch("/{faculty_no}", response_model=FacultyResponse)
def update_faculty(faculty_no: str, data: FacultyUpdate, db: Session = Depends(get_db)):
    try:
        record = faculties_crud.update_faculty(db, faculty_no, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Faculty record not found.")
    return record


@router.delete("/{faculty_no}", status_code=status.HTTP_204_NO_CONTENT)
def delete_faculty(faculty_no: str, db: Session = Depends(get_db)):
    try:
        record = faculties_crud.delete_faculty(db, faculty_no)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Faculty record not found.")
    return None
