from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from crud import departments as departments_crud

router = APIRouter(prefix="/departments", tags=["Department"])


@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    try:
        return departments_crud.create_department(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return departments_crud.get_departments(db)


@router.get("/{department_code}", response_model=DepartmentResponse)
def get_department(department_code: str, db: Session = Depends(get_db)):
    record = departments_crud.get_department(db, department_code)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department record not found.")
    return record


@router.patch("/{department_code}", response_model=DepartmentResponse)
def update_department(department_code: str, data: DepartmentUpdate, db: Session = Depends(get_db)):
    try:
        record = departments_crud.update_department(db, department_code, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department record not found.")
    return record


@router.delete("/{department_code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(department_code: str, db: Session = Depends(get_db)):
    try:
        record = departments_crud.delete_department(db, department_code)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Department record not found.")
    return None
