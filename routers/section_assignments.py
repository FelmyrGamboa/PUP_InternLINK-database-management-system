from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import SectionAssignmentCreate, SectionAssignmentUpdate, SectionAssignmentResponse
from crud import section_assignments as section_assignments_crud

router = APIRouter(prefix="/section_assignments", tags=["SectionAssignment"])


@router.post("/", response_model=SectionAssignmentResponse, status_code=status.HTTP_201_CREATED)
def create_section_assignment(data: SectionAssignmentCreate, db: Session = Depends(get_db)):
    try:
        return section_assignments_crud.create_section_assignment(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[SectionAssignmentResponse])
def get_section_assignments(db: Session = Depends(get_db)):
    return section_assignments_crud.get_section_assignments(db)


@router.get("/{assignment_id}", response_model=SectionAssignmentResponse)
def get_section_assignment(assignment_id: int, db: Session = Depends(get_db)):
    record = section_assignments_crud.get_section_assignment(db, assignment_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="SectionAssignment record not found.")
    return record


@router.patch("/{assignment_id}", response_model=SectionAssignmentResponse)
def update_section_assignment(assignment_id: int, data: SectionAssignmentUpdate, db: Session = Depends(get_db)):
    try:
        record = section_assignments_crud.update_section_assignment(db, assignment_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="SectionAssignment record not found.")
    return record


@router.delete("/{assignment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_section_assignment(assignment_id: int, db: Session = Depends(get_db)):
    try:
        record = section_assignments_crud.delete_section_assignment(db, assignment_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="SectionAssignment record not found.")
    return None
