from sqlalchemy import select
from sqlalchemy.orm import Session

from models import SectionAssignments
from schemas import SectionAssignmentCreate, SectionAssignmentUpdate


def create_section_assignment(db: Session, data: SectionAssignmentCreate) -> SectionAssignments:
    record = SectionAssignments(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_section_assignments(db: Session) -> list[SectionAssignments]:
    statement = select(SectionAssignments).order_by(SectionAssignments.assignment_id)
    return list(db.scalars(statement).all())


def get_section_assignment(db: Session, assignment_id: int) -> SectionAssignments | None:
    return db.get(SectionAssignments, assignment_id)


def update_section_assignment(
    db: Session,
    assignment_id: int,
    data: SectionAssignmentUpdate,
) -> SectionAssignments | None:
    record = get_section_assignment(db, assignment_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_section_assignment(db: Session, assignment_id: int) -> SectionAssignments | None:
    record = get_section_assignment(db, assignment_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
