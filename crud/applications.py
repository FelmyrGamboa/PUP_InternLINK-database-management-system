from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Applications
from schemas import ApplicationCreate, ApplicationUpdate


def create_application(db: Session, data: ApplicationCreate) -> Applications:
    record = Applications(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_applications(db: Session) -> list[Applications]:
    statement = select(Applications).order_by(Applications.application_id)
    return list(db.scalars(statement).all())


def get_application(db: Session, application_id: int) -> Applications | None:
    return db.get(Applications, application_id)


def update_application(
    db: Session,
    application_id: int,
    data: ApplicationUpdate,
) -> Applications | None:
    record = get_application(db, application_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_application(db: Session, application_id: int) -> Applications | None:
    record = get_application(db, application_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
