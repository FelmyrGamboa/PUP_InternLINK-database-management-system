from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import ProgressReportCreate, ProgressReportUpdate, ProgressReportResponse
from crud import progress_reports as progress_reports_crud

router = APIRouter(prefix="/progress_reports", tags=["Progress Reports"])


@router.post("/", response_model=ProgressReportResponse, status_code=status.HTTP_201_CREATED)
def create_progress_report(data: ProgressReportCreate, db: Session = Depends(get_db)):
    try:
        return progress_reports_crud.create_progress_report(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[ProgressReportResponse])
def get_progress_reports(db: Session = Depends(get_db)):
    return progress_reports_crud.get_progress_reports(db)


@router.get("/{report_id}", response_model=ProgressReportResponse)
def get_progress_report(report_id: int, db: Session = Depends(get_db)):
    record = progress_reports_crud.get_progress_report(db, report_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Progress Reports record not found.")
    return record


@router.patch("/{report_id}", response_model=ProgressReportResponse)
def update_progress_report(report_id: int, data: ProgressReportUpdate, db: Session = Depends(get_db)):
    try:
        record = progress_reports_crud.update_progress_report(db, report_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Progress Reports record not found.")
    return record


@router.delete("/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_progress_report(report_id: int, db: Session = Depends(get_db)):
    try:
        record = progress_reports_crud.delete_progress_report(db, report_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Progress Reports record not found.")
    return None
