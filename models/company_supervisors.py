from typing import TYPE_CHECKING
from sqlalchemy import Boolean, CheckConstraint, Enum, ForeignKey, ForeignKeyConstraint, Integer, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .users import Users
    from .companies import Companies
    from .internship_placements import InternshipPlacements


class CompanySupervisors(Base):
    __tablename__ = "company_supervisors"
    __table_args__ = (
        ForeignKeyConstraint(["user_id", "user_role"], ["users.user_id", "users.user_role"], name="fk_company_supervisors_users"),
        CheckConstraint("user_role IN ('company', 'supervisor')", name="chk_supervisors_role"),
        UniqueConstraint("user_id", name="uq_company_supervisors_user_id"),
    )

    supervisor_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    user_role: Mapped[str] = mapped_column(Enum("student", "faculty", "company", "supervisor"), nullable=False, server_default=text("'supervisor'"))
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.company_id", name="fk_supervisors_companies"), nullable=False)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    company_position: Mapped[str] = mapped_column(String(100), nullable=False)
    company_department: Mapped[str] = mapped_column(String(100), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("1"))

    user: Mapped["Users"] = relationship(back_populates="company_supervisor")
    company: Mapped["Companies"] = relationship(back_populates="supervisors")
    placements: Mapped[list["InternshipPlacements"]] = relationship(back_populates="supervisor", foreign_keys="InternshipPlacements.supervisor_id")
