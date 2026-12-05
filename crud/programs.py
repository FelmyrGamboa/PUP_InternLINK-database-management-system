from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Programs
from schemas import ProgramCreate, ProgramUpdate


def create_program(db: Session, data: ProgramCreate) -> Programs:
    record = Programs(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_programs(db: Session) -> list[Programs]:
    statement = select(Programs).order_by(Programs.program_code)
    return list(db.scalars(statement).all())


def get_program(db: Session, program_code: str) -> Programs | None:
    return db.get(Programs, program_code)


def update_program(
    db: Session,
    program_code: str,
    data: ProgramUpdate,
) -> Programs | None:
    record = get_program(db, program_code)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_program(db: Session, program_code: str) -> Programs | None:
    record = get_program(db, program_code)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
