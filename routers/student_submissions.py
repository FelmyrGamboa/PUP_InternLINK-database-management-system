from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentSubmissionCreate, StudentSubmissionUpdate, StudentSubmissionResponse
from crud import student_submissions as student_submissions_crud

router = APIRouter(prefix="/student_submissions", tags=["StudentSubmission"])


@router.post("/", response_model=StudentSubmissionResponse, status_code=status.HTTP_201_CREATED)
def create_student_submission(data: StudentSubmissionCreate, db: Session = Depends(get_db)):
    try:
        return student_submissions_crud.create_student_submission(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[StudentSubmissionResponse])
def get_student_submissions(db: Session = Depends(get_db)):
    return student_submissions_crud.get_student_submissions(db)


@router.get("/{submission_id}", response_model=StudentSubmissionResponse)
def get_student_submission(submission_id: int, db: Session = Depends(get_db)):
    record = student_submissions_crud.get_student_submission(db, submission_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="StudentSubmission record not found.")
    return record


@router.patch("/{submission_id}", response_model=StudentSubmissionResponse)
def update_student_submission(submission_id: int, data: StudentSubmissionUpdate, db: Session = Depends(get_db)):
    try:
        record = student_submissions_crud.update_student_submission(db, submission_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="StudentSubmission record not found.")
    return record


@router.delete("/{submission_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student_submission(submission_id: int, db: Session = Depends(get_db)):
    try:
        record = student_submissions_crud.delete_student_submission(db, submission_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="StudentSubmission record not found.")
    return None
