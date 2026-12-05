from sqlalchemy import select
from sqlalchemy.orm import Session

from models import InternshipOpportunities
from schemas import InternshipOpportunityCreate, InternshipOpportunityUpdate


def create_internship_opportunity(db: Session, data: InternshipOpportunityCreate) -> InternshipOpportunities:
    record = InternshipOpportunities(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_internship_opportunities(db: Session) -> list[InternshipOpportunities]:
    statement = select(InternshipOpportunities).order_by(InternshipOpportunities.opportunity_id)
    return list(db.scalars(statement).all())


def get_internship_opportunity(db: Session, opportunity_id: int) -> InternshipOpportunities | None:
    return db.get(InternshipOpportunities, opportunity_id)


def update_internship_opportunity(
    db: Session,
    opportunity_id: int,
    data: InternshipOpportunityUpdate,
) -> InternshipOpportunities | None:
    record = get_internship_opportunity(db, opportunity_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_internship_opportunity(db: Session, opportunity_id: int) -> InternshipOpportunities | None:
    record = get_internship_opportunity(db, opportunity_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
