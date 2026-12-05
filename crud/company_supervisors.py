from sqlalchemy import select
from sqlalchemy.orm import Session

from models import CompanySupervisors
from schemas import CompanySupervisorCreate, CompanySupervisorUpdate


def create_company_supervisor(db: Session, data: CompanySupervisorCreate) -> CompanySupervisors:
    record = CompanySupervisors(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_company_supervisors(db: Session) -> list[CompanySupervisors]:
    statement = select(CompanySupervisors).order_by(CompanySupervisors.supervisor_id)
    return list(db.scalars(statement).all())


def get_company_supervisor(db: Session, supervisor_id: int) -> CompanySupervisors | None:
    return db.get(CompanySupervisors, supervisor_id)


def update_company_supervisor(
    db: Session,
    supervisor_id: int,
    data: CompanySupervisorUpdate,
) -> CompanySupervisors | None:
    record = get_company_supervisor(db, supervisor_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_company_supervisor(db: Session, supervisor_id: int) -> CompanySupervisors | None:
    record = get_company_supervisor(db, supervisor_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
