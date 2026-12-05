from sqlalchemy import select
from sqlalchemy.orm import Session

from models import ProgressReport
from schemas import ProgressReportCreate, ProgressReportUpdate


def create_progress_report(db: Session, data: ProgressReportCreate) -> ProgressReport:
    record = ProgressReport(**data.model_dump(exclude_unset=True))
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_progress_reports(db: Session) -> list[ProgressReport]:
    statement = select(ProgressReport).order_by(ProgressReport.report_id)
    return list(db.scalars(statement).all())


def get_progress_report(db: Session, report_id: int) -> ProgressReport | None:
    return db.get(ProgressReport, report_id)


def update_progress_report(
    db: Session,
    report_id: int,
    data: ProgressReportUpdate,
) -> ProgressReport | None:
    record = get_progress_report(db, report_id)
    if record is None:
        return None

    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


def delete_progress_report(db: Session, report_id: int) -> ProgressReport | None:
    record = get_progress_report(db, report_id)
    if record is None:
        return None

    db.delete(record)
    db.commit()
    return record
