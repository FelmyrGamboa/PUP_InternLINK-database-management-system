from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, Date, Integer, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .company_supervisors import CompanySupervisors
    from .internship_opportunities import InternshipOpportunities


class Companies(Base):
    __tablename__ = "companies"
    __table_args__ = (
        UniqueConstraint("contact_email", name="uq_companies_email"),
        CheckConstraint("moa_end > moa_start", name="chk_companies_moa_dates"),
    )

    company_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    company_name: Mapped[str] = mapped_column(String(150), nullable=False)
    address: Mapped[str] = mapped_column(String(200), nullable=False)
    contact_email: Mapped[str] = mapped_column(String(100), nullable=False)
    moa_start: Mapped[date] = mapped_column(Date, nullable=False)
    moa_end: Mapped[date] = mapped_column(Date, nullable=False)
    contact_no: Mapped[str | None] = mapped_column(String(20))
    moa_file_path: Mapped[str | None] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("1"))

    supervisors: Mapped[list["CompanySupervisors"]] = relationship(back_populates="company")
    opportunities: Mapped[list["InternshipOpportunities"]] = relationship(back_populates="company")
