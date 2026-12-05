from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import RequirementCreate, RequirementUpdate, RequirementResponse
from crud import requirements as requirements_crud

router = APIRouter(prefix="/requirements", tags=["Requirement"])


@router.post("/", response_model=RequirementResponse, status_code=status.HTTP_201_CREATED)
def create_requirement(data: RequirementCreate, db: Session = Depends(get_db)):
    try:
        return requirements_crud.create_requirement(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[RequirementResponse])
def get_requirements(db: Session = Depends(get_db)):
    return requirements_crud.get_requirements(db)


@router.get("/{requirement_id}", response_model=RequirementResponse)
def get_requirement(requirement_id: int, db: Session = Depends(get_db)):
    record = requirements_crud.get_requirement(db, requirement_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Requirement record not found.")
    return record


@router.patch("/{requirement_id}", response_model=RequirementResponse)
def update_requirement(requirement_id: int, data: RequirementUpdate, db: Session = Depends(get_db)):
    try:
        record = requirements_crud.update_requirement(db, requirement_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Requirement record not found.")
    return record


@router.delete("/{requirement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_requirement(requirement_id: int, db: Session = Depends(get_db)):
    try:
        record = requirements_crud.delete_requirement(db, requirement_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Requirement record not found.")
    return None
