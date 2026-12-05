from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Colleges
from schemas import CollegeCreate, CollegeUpdate


# CREATE
def create_college(db: Session, college: CollegeCreate) -> Colleges:
    db_college = Colleges(
        college_code=college.college_code,
        college_name=college.college_name
    )

    db.add(db_college)
    db.commit()
    db.refresh(db_college)

    return db_college


# READ ALL
def get_colleges(db: Session) -> list[Colleges]:
    statement = select(Colleges).order_by(Colleges.college_code)

    return db.scalars(statement).all()


# READ ONE
def get_college(db: Session, college_code: str) -> Colleges | None:
    statement = select(Colleges).where(
        Colleges.college_code == college_code
    )

    return db.scalar(statement)


# UPDATE
def update_college(
    db: Session,
    college_code: str,
    college: CollegeUpdate,
) -> Colleges | None:
    db_college = get_college(db, college_code)

    if not db_college:
        return None

    update_data = college.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_college, key, value)

    db.commit()
    db.refresh(db_college)

    return db_college


# DELETE
def delete_college(db: Session, college_code: str) -> Colleges | None:
    db_college = get_college(db, college_code)

    if not db_college:
        return None

    db.delete(db_college)
    db.commit()

    return db_college
