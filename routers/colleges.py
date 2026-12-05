from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from schemas.colleges import (
    CollegeCreate,
    CollegeUpdate,
    CollegeResponse
)
from crud import colleges as college_crud


router = APIRouter(
    prefix="/colleges",
    tags=["Colleges"]
)


# CREATE
@router.post(
    "/",
    response_model=CollegeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_college(
    college: CollegeCreate,
    db: Session = Depends(get_db)
):
    try:
        return college_crud.create_college(db, college)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="College code already exists."
        )


# READ ALL
@router.get(
    "/",
    response_model=list[CollegeResponse]
)
def get_colleges(db: Session = Depends(get_db)):
    return college_crud.get_colleges(db)


# READ ONE
@router.get(
    "/{college_code}",
    response_model=CollegeResponse
)
def get_college(
    college_code: str,
    db: Session = Depends(get_db)
):
    college = college_crud.get_college(db, college_code)

    if not college:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="College not found."
        )

    return college


# UPDATE
@router.patch(
    "/{college_code}",
    response_model=CollegeResponse
)
def update_college(
    college_code: str,
    college: CollegeUpdate,
    db: Session = Depends(get_db)
):
    updated_college = college_crud.update_college(
        db,
        college_code,
        college
    )

    if not updated_college:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="College not found."
        )

    return updated_college


# DELETE
@router.delete(
    "/{college_code}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_college(
    college_code: str,
    db: Session = Depends(get_db)
):
    deleted_college = college_crud.delete_college(
        db,
        college_code
    )

    if not deleted_college:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="College not found."
        )

    return None