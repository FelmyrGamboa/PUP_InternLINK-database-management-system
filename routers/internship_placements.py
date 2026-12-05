from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import InternshipPlacementCreate, InternshipPlacementUpdate, InternshipPlacementResponse
from crud import internship_placements as internship_placements_crud

router = APIRouter(prefix="/internship_placements", tags=["InternshipPlacement"])


@router.post("/", response_model=InternshipPlacementResponse, status_code=status.HTTP_201_CREATED)
def create_internship_placement(data: InternshipPlacementCreate, db: Session = Depends(get_db)):
    try:
        return internship_placements_crud.create_internship_placement(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[InternshipPlacementResponse])
def get_internship_placements(db: Session = Depends(get_db)):
    return internship_placements_crud.get_internship_placements(db)


@router.get("/{placement_id}", response_model=InternshipPlacementResponse)
def get_internship_placement(placement_id: int, db: Session = Depends(get_db)):
    record = internship_placements_crud.get_internship_placement(db, placement_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipPlacement record not found.")
    return record


@router.patch("/{placement_id}", response_model=InternshipPlacementResponse)
def update_internship_placement(placement_id: int, data: InternshipPlacementUpdate, db: Session = Depends(get_db)):
    try:
        record = internship_placements_crud.update_internship_placement(db, placement_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipPlacement record not found.")
    return record


@router.delete("/{placement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_internship_placement(placement_id: int, db: Session = Depends(get_db)):
    try:
        record = internship_placements_crud.delete_internship_placement(db, placement_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipPlacement record not found.")
    return None
