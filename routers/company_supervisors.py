from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import CompanySupervisorCreate, CompanySupervisorUpdate, CompanySupervisorResponse
from crud import company_supervisors as company_supervisors_crud

router = APIRouter(prefix="/company_supervisors", tags=["CompanySupervisor"])


@router.post("/", response_model=CompanySupervisorResponse, status_code=status.HTTP_201_CREATED)
def create_company_supervisor(data: CompanySupervisorCreate, db: Session = Depends(get_db)):
    try:
        return company_supervisors_crud.create_company_supervisor(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[CompanySupervisorResponse])
def get_company_supervisors(db: Session = Depends(get_db)):
    return company_supervisors_crud.get_company_supervisors(db)


@router.get("/{supervisor_id}", response_model=CompanySupervisorResponse)
def get_company_supervisor(supervisor_id: int, db: Session = Depends(get_db)):
    record = company_supervisors_crud.get_company_supervisor(db, supervisor_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CompanySupervisor record not found.")
    return record


@router.patch("/{supervisor_id}", response_model=CompanySupervisorResponse)
def update_company_supervisor(supervisor_id: int, data: CompanySupervisorUpdate, db: Session = Depends(get_db)):
    try:
        record = company_supervisors_crud.update_company_supervisor(db, supervisor_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CompanySupervisor record not found.")
    return record


@router.delete("/{supervisor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_company_supervisor(supervisor_id: int, db: Session = Depends(get_db)):
    try:
        record = company_supervisors_crud.delete_company_supervisor(db, supervisor_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CompanySupervisor record not found.")
    return None
