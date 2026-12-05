from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import InternshipOpportunityCreate, InternshipOpportunityUpdate, InternshipOpportunityResponse
from crud import internship_opportunities as internship_opportunities_crud

router = APIRouter(prefix="/internship_opportunities", tags=["InternshipOpportunity"])


@router.post("/", response_model=InternshipOpportunityResponse, status_code=status.HTTP_201_CREATED)
def create_internship_opportunity(data: InternshipOpportunityCreate, db: Session = Depends(get_db)):
    try:
        return internship_opportunities_crud.create_internship_opportunity(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[InternshipOpportunityResponse])
def get_internship_opportunities(db: Session = Depends(get_db)):
    return internship_opportunities_crud.get_internship_opportunities(db)


@router.get("/{opportunity_id}", response_model=InternshipOpportunityResponse)
def get_internship_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    record = internship_opportunities_crud.get_internship_opportunity(db, opportunity_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipOpportunity record not found.")
    return record


@router.patch("/{opportunity_id}", response_model=InternshipOpportunityResponse)
def update_internship_opportunity(opportunity_id: int, data: InternshipOpportunityUpdate, db: Session = Depends(get_db)):
    try:
        record = internship_opportunities_crud.update_internship_opportunity(db, opportunity_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipOpportunity record not found.")
    return record


@router.delete("/{opportunity_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_internship_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    try:
        record = internship_opportunities_crud.delete_internship_opportunity(db, opportunity_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="InternshipOpportunity record not found.")
    return None
