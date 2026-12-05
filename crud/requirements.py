from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Requirements
from schemas import RequirementCreate, RequirementUpdate


def create_requirement(db: Session, data: RequirementCreate) -> Requirements:
    record = Requirements(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_requirements(db: Session) -> list[Requirements]:
    statement = select(Requirements).order_by(Requirements.requirement_id)
    return list(db.scalars(statement).all())


def get_requirement(db: Session, requirement_id: int) -> Requirements | None:
    return db.get(Requirements, requirement_id)


def update_requirement(
    db: Session,
    requirement_id: int,
    data: RequirementUpdate,
) -> Requirements | None:
    record = get_requirement(db, requirement_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_requirement(db: Session, requirement_id: int) -> Requirements | None:
    record = get_requirement(db, requirement_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
