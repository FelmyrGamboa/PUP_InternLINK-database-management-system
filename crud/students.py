from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Students
from schemas import StudentCreate, StudentUpdate


def create_student(db: Session, data: StudentCreate) -> Students:
    record = Students(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_students(db: Session) -> list[Students]:
    statement = select(Students).order_by(Students.student_no)
    return list(db.scalars(statement).all())


def get_student(db: Session, student_no: str) -> Students | None:
    return db.get(Students, student_no)


def update_student(
    db: Session,
    student_no: str,
    data: StudentUpdate,
) -> Students | None:
    record = get_student(db, student_no)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_student(db: Session, student_no: str) -> Students | None:
    record = get_student(db, student_no)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
