from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Companies
from schemas import CompanyCreate, CompanyUpdate


def create_company(db: Session, data: CompanyCreate) -> Companies:
    record = Companies(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_companies(db: Session) -> list[Companies]:
    statement = select(Companies).order_by(Companies.company_id)
    return list(db.scalars(statement).all())


def get_company(db: Session, company_id: int) -> Companies | None:
    return db.get(Companies, company_id)


def update_company(
    db: Session,
    company_id: int,
    data: CompanyUpdate,
) -> Companies | None:
    record = get_company(db, company_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_company(db: Session, company_id: int) -> Companies | None:
    record = get_company(db, company_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
