from sqlalchemy import select
from sqlalchemy.orm import Session

from models import InternshipPlacements
from schemas import InternshipPlacementCreate, InternshipPlacementUpdate


def create_internship_placement(db: Session, data: InternshipPlacementCreate) -> InternshipPlacements:
    record = InternshipPlacements(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_internship_placements(db: Session) -> list[InternshipPlacements]:
    statement = select(InternshipPlacements).order_by(InternshipPlacements.placement_id)
    return list(db.scalars(statement).all())


def get_internship_placement(db: Session, placement_id: int) -> InternshipPlacements | None:
    return db.get(InternshipPlacements, placement_id)


def update_internship_placement(
    db: Session,
    placement_id: int,
    data: InternshipPlacementUpdate,
) -> InternshipPlacements | None:
    record = get_internship_placement(db, placement_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_internship_placement(db: Session, placement_id: int) -> InternshipPlacements | None:
    record = get_internship_placement(db, placement_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
