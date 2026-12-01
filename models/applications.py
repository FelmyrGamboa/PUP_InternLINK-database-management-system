from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, Enum, ForeignKey, Integer, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .internship_opportunities import InternshipOpportunities
    from .internship_placements import InternshipPlacements


class Applications(Base):
    __tablename__ = "applications"

    application_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_no: Mapped[str] = mapped_column(ForeignKey("students.student_no", name="fk_applications_student"), nullable=False)
    opportunity_id: Mapped[int] = mapped_column(ForeignKey("internship_opportunities.opportunity_id", name="fk_applications_opp"), nullable=False)
    date_applied: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))
    application_status: Mapped[str] = mapped_column(
        Enum("accepted", "pending", "rejected", "withdrawn"), nullable=False, server_default=text("'pending'")
    )

    student: Mapped["Students"] = relationship(back_populates="applications")
    opportunity: Mapped["InternshipOpportunities"] = relationship(back_populates="applications")
    placement: Mapped["InternshipPlacements | None"] = relationship(back_populates="application", uselist=False)
