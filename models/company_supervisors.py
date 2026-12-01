from typing import TYPE_CHECKING
from sqlalchemy import Boolean, ForeignKey, Integer, String, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .users import Users
    from .companies import Companies
    from .internship_placements import InternshipPlacements


class CompanySupervisors(Base):
    __tablename__ = "company_supervisors"

    supervisor_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id", name="fk_company_supervisors_users"), nullable=False, unique=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.company_id", name="fk_supervisors_companies"), nullable=False)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    company_position: Mapped[str] = mapped_column(String(100), nullable=False)
    company_department: Mapped[str] = mapped_column(String(100), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("1"))

    user: Mapped["Users"] = relationship(back_populates="company_supervisor")
    company: Mapped["Companies"] = relationship(back_populates="supervisors")
    placements: Mapped[list["InternshipPlacements"]] = relationship(back_populates="supervisor")
