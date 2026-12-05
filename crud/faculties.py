from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Faculties
from schemas import FacultyCreate, FacultyUpdate


def create_faculty(db: Session, data: FacultyCreate) -> Faculties:
    record = Faculties(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_faculties(db: Session) -> list[Faculties]:
    statement = select(Faculties).order_by(Faculties.faculty_no)
    return list(db.scalars(statement).all())


def get_faculty(db: Session, faculty_no: str) -> Faculties | None:
    return db.get(Faculties, faculty_no)


def update_faculty(
    db: Session,
    faculty_no: str,
    data: FacultyUpdate,
) -> Faculties | None:
    record = get_faculty(db, faculty_no)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_faculty(db: Session, faculty_no: str) -> Faculties | None:
    record = get_faculty(db, faculty_no)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
