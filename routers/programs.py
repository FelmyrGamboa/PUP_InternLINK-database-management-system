from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas import ProgramCreate, ProgramUpdate, ProgramResponse
from crud import programs as programs_crud

router = APIRouter(prefix="/programs", tags=["Program"])


@router.post("/", response_model=ProgramResponse, status_code=status.HTTP_201_CREATED)
def create_program(data: ProgramCreate, db: Session = Depends(get_db)):
    try:
        return programs_crud.create_program(db, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The record conflicts with an existing record or database constraint.") from exc


@router.get("/", response_model=list[ProgramResponse])
def get_programs(db: Session = Depends(get_db)):
    return programs_crud.get_programs(db)


@router.get("/{program_code}", response_model=ProgramResponse)
def get_program(program_code: str, db: Session = Depends(get_db)):
    record = programs_crud.get_program(db, program_code)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program record not found.")
    return record


@router.patch("/{program_code}", response_model=ProgramResponse)
def update_program(program_code: str, data: ProgramUpdate, db: Session = Depends(get_db)):
    try:
        record = programs_crud.update_program(db, program_code, data)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The update conflicts with an existing record or database constraint.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program record not found.")
    return record


@router.delete("/{program_code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_program(program_code: str, db: Session = Depends(get_db)):
    try:
        record = programs_crud.delete_program(db, program_code)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This record is still referenced by other records.") from exc
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program record not found.")
    return None
