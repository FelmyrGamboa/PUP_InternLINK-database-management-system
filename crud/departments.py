from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Departments
from schemas import DepartmentCreate, DepartmentUpdate


def create_department(db: Session, data: DepartmentCreate) -> Departments:
    record = Departments(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_departments(db: Session) -> list[Departments]:
    statement = select(Departments).order_by(Departments.department_code)
    return list(db.scalars(statement).all())


def get_department(db: Session, department_code: str) -> Departments | None:
    return db.get(Departments, department_code)


def update_department(
    db: Session,
    department_code: str,
    data: DepartmentUpdate,
) -> Departments | None:
    record = get_department(db, department_code)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_department(db: Session, department_code: str) -> Departments | None:
    record = get_department(db, department_code)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
