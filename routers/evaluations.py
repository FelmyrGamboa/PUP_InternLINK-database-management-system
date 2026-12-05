from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import EvaluationCreate, EvaluationUpdate, EvaluationResponse
from crud import evaluations as evaluations_crud

router = APIRouter(prefix="/evaluations", tags=["Evaluation"])


@router.post("/", response_model=EvaluationResponse, status_code=status.HTTP_201_CREATED)
def create_evaluation(data: EvaluationCreate, db: Session = Depends(get_db)):
    try:
        return evaluations_crud.create_evaluation(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[EvaluationResponse])
def get_evaluations(db: Session = Depends(get_db)):
    return evaluations_crud.get_evaluations(db)


@router.get("/{evaluation_id}", response_model=EvaluationResponse)
def get_evaluation(evaluation_id: int, db: Session = Depends(get_db)):
    record = evaluations_crud.get_evaluation(db, evaluation_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evaluation record not found.")
    return record


@router.patch("/{evaluation_id}", response_model=EvaluationResponse)
def update_evaluation(evaluation_id: int, data: EvaluationUpdate, db: Session = Depends(get_db)):
    try:
        record = evaluations_crud.update_evaluation(db, evaluation_id, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evaluation record not found.")
    return record


@router.delete("/{evaluation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_evaluation(evaluation_id: int, db: Session = Depends(get_db)):
    try:
        record = evaluations_crud.delete_evaluation(db, evaluation_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evaluation record not found.")
    return None
