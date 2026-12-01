from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, Enum, ForeignKey, Integer, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .applications import Applications
    from .faculties import Faculties
    from .company_supervisors import CompanySupervisors
    from .evaluations import Evaluations


class InternshipPlacements(Base):
    __tablename__ = "internship_placements"
    __table_args__ = (
        UniqueConstraint("application_id", name="uq_applicatons"),
        CheckConstraint("end_date >= start_date", name="chk_placement_dates"),
        CheckConstraint("required_hours > 0", name="chk_req_hours"),
    )

    placement_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.application_id", name="fk_placements_applicaton"), nullable=False)
    adviser_id: Mapped[str] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_placements_adivser"), nullable=False)
    supervisor_id: Mapped[int] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_placements_supervisor"), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    required_hours: Mapped[int] = mapped_column(Integer, nullable=False)
    placement_status: Mapped[str] = mapped_column(Enum("completed", "active", "terminated"), nullable=False, server_default=text("'active'"))
    certificate_no: Mapped[str | None] = mapped_column(String(50), nullable=True)
    date_issued: Mapped[date | None] = mapped_column(Date, nullable=True)

    application: Mapped["Applications"] = relationship(back_populates="placement")
    adviser: Mapped["Faculties"] = relationship(back_populates="advised_placements")
    supervisor: Mapped["CompanySupervisors"] = relationship(back_populates="placements")
    evaluations: Mapped[list["Evaluations"]] = relationship(back_populates="placement")
