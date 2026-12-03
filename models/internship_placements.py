from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, DateTime, Enum, ForeignKey, Integer, String, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .applications import Applications
    from .faculties import Faculties
    from .company_supervisors import CompanySupervisors
    from .evaluations import Evaluations
    from .progress_report import ProgressReport


class InternshipPlacements(Base):
    __tablename__ = "internship_placements"
    __table_args__ = (
        UniqueConstraint("application_id", name="uq_placements_application"),
        UniqueConstraint("certificate_no", name="uq_placements_certificate"),
        CheckConstraint("end_date >= start_date", name="chk_placement_dates"),
        CheckConstraint("required_hours > 0", name="chk_req_hours"),
        CheckConstraint("(certificate_no IS NULL AND date_issued IS NULL) OR (certificate_no IS NOT NULL AND date_issued IS NOT NULL)", name="chk_certificate_pair"),
        CheckConstraint("(hours_approved_by IS NULL AND hours_approved_at IS NULL) OR (hours_approved_by IS NOT NULL AND hours_approved_at IS NOT NULL)", name="chk_hours_approval_pair"),
        CheckConstraint("placement_status <> 'completed' OR confirmed_by IS NOT NULL", name="chk_placement_confirmed"),
        CheckConstraint("placement_status <> 'completed' OR hours_approved_by IS NOT NULL", name="chk_placement_hours_approved"),
    )

    placement_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.application_id", name="fk_placements_application"), nullable=False)
    adviser_id: Mapped[str] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_placements_adviser"), nullable=False)
    supervisor_id: Mapped[int] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_placements_supervisor"), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    required_hours: Mapped[int] = mapped_column(Integer, nullable=False)
    placement_status: Mapped[str] = mapped_column(Enum("completed", "active", "terminated"), nullable=False, server_default=text("'active'"))
    hours_approved_by: Mapped[int | None] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_placements_hours_approver"))
    hours_approved_at: Mapped[datetime | None] = mapped_column(DateTime)
    confirmed_by: Mapped[str | None] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_placements_confirmer"))
    confirmed_at: Mapped[datetime | None] = mapped_column(DateTime)
    certificate_no: Mapped[str | None] = mapped_column(String(50), nullable=True)
    date_issued: Mapped[date | None] = mapped_column(Date, nullable=True)
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"), onupdate=text("CURRENT_TIMESTAMP"))

    application: Mapped["Applications"] = relationship(back_populates="placement")
    adviser: Mapped["Faculties"] = relationship(back_populates="advised_placements", foreign_keys=[adviser_id])
    supervisor: Mapped["CompanySupervisors"] = relationship(back_populates="placements", foreign_keys=[supervisor_id])
    evaluations: Mapped[list["Evaluations"]] = relationship(back_populates="placement")
    progress_reports: Mapped[list["ProgressReport"]] = relationship()
