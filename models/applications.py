from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, DateTime, Enum, ForeignKey, Integer, String, Text, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .internship_opportunities import InternshipOpportunities
    from .internship_placements import InternshipPlacements
    from .company_supervisors import CompanySupervisors


class Applications(Base):
    __tablename__ = "applications"
    __table_args__ = (
        UniqueConstraint("student_no", "opportunity_id", name="uq_applications_student_opp"),
        CheckConstraint("application_status NOT IN ('accepted', 'rejected') OR decided_by IS NOT NULL", name="chk_applications_decided"),
    )

    application_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_no: Mapped[str] = mapped_column(ForeignKey("students.student_no", name="fk_applications_student"), nullable=False)
    opportunity_id: Mapped[int] = mapped_column(ForeignKey("internship_opportunities.opportunity_id", name="fk_applications_opp"), nullable=False)
    date_applied: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))
    application_status: Mapped[str] = mapped_column(
        Enum("accepted", "pending", "rejected", "withdrawn"), nullable=False, server_default=text("'pending'")
    )
    decided_by: Mapped[int | None] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_applications_decider"))
    decision_remarks: Mapped[str | None] = mapped_column(Text)
    decided_at: Mapped[datetime | None] = mapped_column(DateTime)
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"), onupdate=text("CURRENT_TIMESTAMP"))

    student: Mapped["Students"] = relationship(back_populates="applications")
    opportunity: Mapped["InternshipOpportunities"] = relationship(back_populates="applications")
    decider: Mapped["CompanySupervisors | None"] = relationship()
    placement: Mapped["InternshipPlacements | None"] = relationship(back_populates="application", uselist=False)
