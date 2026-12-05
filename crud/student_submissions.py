from sqlalchemy import select
from sqlalchemy.orm import Session

from models import StudentSubmissons
from schemas import StudentSubmissionCreate, StudentSubmissionUpdate


def create_student_submission(db: Session, data: StudentSubmissionCreate) -> StudentSubmissons:
    record = StudentSubmissons(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_student_submissions(db: Session) -> list[StudentSubmissons]:
    statement = select(StudentSubmissons).order_by(StudentSubmissons.submission_id)
    return list(db.scalars(statement).all())


def get_student_submission(db: Session, submission_id: int) -> StudentSubmissons | None:
    return db.get(StudentSubmissons, submission_id)


def update_student_submission(
    db: Session,
    submission_id: int,
    data: StudentSubmissionUpdate,
) -> StudentSubmissons | None:
    record = get_student_submission(db, submission_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_student_submission(db: Session, submission_id: int) -> StudentSubmissons | None:
    record = get_student_submission(db, submission_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
