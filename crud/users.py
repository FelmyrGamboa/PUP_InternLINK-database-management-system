from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Users
from schemas import UserCreate, UserUpdate


def create_user(db: Session, data: UserCreate) -> Users:
    record = Users(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_users(db: Session) -> list[Users]:
    statement = select(Users).order_by(Users.user_id)
    return list(db.scalars(statement).all())


def get_user(db: Session, user_id: int) -> Users | None:
    return db.get(Users, user_id)


def update_user(
    db: Session,
    user_id: int,
    data: UserUpdate,
) -> Users | None:
    record = get_user(db, user_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_user(db: Session, user_id: int) -> Users | None:
    record = get_user(db, user_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
