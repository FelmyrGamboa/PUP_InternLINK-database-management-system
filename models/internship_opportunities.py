from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Integer, String, Text, TIMESTAMP, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .companies import Companies
    from .faculties import Faculties
    from .applications import Applications


class InternshipOpportunities(Base):
    __tablename__ = "internship_opportunities"
    __table_args__ = (CheckConstraint("slots > 0", name="chk_opportunites_slots"),)

    opportunity_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.company_id", name="fk_oppurtunities_company"), nullable=False)
    approved_by: Mapped[str] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_oppurtunites_approver"), nullable=False)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    opp_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    slots: Mapped[int] = mapped_column(Integer, nullable=False)
    opp_status: Mapped[str] = mapped_column(Enum("active", "filled", "draft", "archived"), nullable=False, server_default=text("'draft'"))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("(now())"))
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("(now())"), onupdate=text("CURRENT_TIMESTAMP"))

    company: Mapped["Companies"] = relationship(back_populates="opportunities")
    approver: Mapped["Faculties"] = relationship(back_populates="approved_opportunities")
    applications: Mapped[list["Applications"]] = relationship(back_populates="opportunity")
