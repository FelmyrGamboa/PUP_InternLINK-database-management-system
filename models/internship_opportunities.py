from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Integer, String, Text, TIMESTAMP, JSON, Date, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .companies import Companies
    from .faculties import Faculties
    from .applications import Applications
    from .company_supervisors import CompanySupervisors


class InternshipOpportunities(Base):
    __tablename__ = "internship_opportunities"
    __table_args__ = (CheckConstraint("slots > 0", name="chk_opportunities_slots"), CheckConstraint("required_hours > 0", name="chk_opportunities_hours"), CheckConstraint("opp_status IN ('pending_company','pending_coordinator','deactivated') OR reviewed_by IS NOT NULL", name="chk_opportunities_reviewed"))

    opportunity_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.company_id", name="fk_opportunities_company"), nullable=False)
    supervisor_id: Mapped[int | None] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_opportunities_supervisor"))
    reviewed_by: Mapped[str | None] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_opportunities_reviewer"))
    review_remarks: Mapped[str | None] = mapped_column(Text)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    opp_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    qualifications: Mapped[str | None] = mapped_column(Text)
    skills: Mapped[str | None] = mapped_column(Text)
    responsibilities: Mapped[str | None] = mapped_column(Text)
    slots: Mapped[int] = mapped_column(Integer, nullable=False)
    required_hours: Mapped[int | None] = mapped_column(Integer)
    location: Mapped[str | None] = mapped_column(String(150))
    work_mode: Mapped[str] = mapped_column(Enum("onsite", "remote", "hybrid"), nullable=False, server_default=text("'onsite'"))
    target_programs: Mapped[dict | None] = mapped_column(JSON)
    application_deadline: Mapped[date | None] = mapped_column(Date)
    opp_status: Mapped[str] = mapped_column(Enum("pending_company", "pending_coordinator", "approved", "active", "filled", "deactivated", "rejected"), nullable=False, server_default=text("'pending_company'"))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("(now())"))
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("(now())"), onupdate=text("CURRENT_TIMESTAMP"))

    company: Mapped["Companies"] = relationship(back_populates="opportunities")
    approver: Mapped["Faculties | None"] = relationship(back_populates="approved_opportunities")
    supervisor: Mapped["CompanySupervisors | None"] = relationship()
    applications: Mapped[list["Applications"]] = relationship(back_populates="opportunity")
