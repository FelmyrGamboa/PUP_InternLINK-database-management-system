from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Evaluations
from schemas import EvaluationCreate, EvaluationUpdate


def create_evaluation(db: Session, data: EvaluationCreate) -> Evaluations:
    record = Evaluations(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_evaluations(db: Session) -> list[Evaluations]:
    statement = select(Evaluations).order_by(Evaluations.evaluation_id)
    return list(db.scalars(statement).all())


def get_evaluation(db: Session, evaluation_id: int) -> Evaluations | None:
    return db.get(Evaluations, evaluation_id)


def update_evaluation(
    db: Session,
    evaluation_id: int,
    data: EvaluationUpdate,
) -> Evaluations | None:
    record = get_evaluation(db, evaluation_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_evaluation(db: Session, evaluation_id: int) -> Evaluations | None:
    record = get_evaluation(db, evaluation_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
