from typing import TYPE_CHECKING
from sqlalchemy import CHAR, CheckConstraint, Enum, ForeignKey, ForeignKeyConstraint, Boolean, Integer, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

if TYPE_CHECKING:
    from .users import Users
    from .departments import Departments
    from .internship_opportunities import InternshipOpportunities
    from .internship_placements import InternshipPlacements
    from .evaluations import Evaluations

class Faculties(Base): 
    __tablename__ = "faculties"
    __table_args__ = (ForeignKeyConstraint(["user_id", "user_role"], ["users.user_id", "users.user_role"], name="fk_faculty_users"), CheckConstraint("user_role = 'faculty'", name="chk_faculty_role"), UniqueConstraint("user_id", name="uq_faculty_user_id"))

    faculty_no : Mapped[str] = mapped_column(CHAR(12), primary_key=True)
    user_id : Mapped[int] = mapped_column(Integer, nullable=False)
    user_role: Mapped[str] = mapped_column(Enum("student", "faculty", "company", "supervisor"), nullable=False, server_default=text("'faculty'"))
    department_code : Mapped[str] = mapped_column(
        ForeignKey("departments.department_code", name="fk_faculty_departments"), 
        nullable=False, 
    )
    is_coordinator : Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=text("0")
    )
    user: Mapped["Users"] = relationship(back_populates="faculty")

    department: Mapped["Departments"] = relationship(back_populates="faculties")
    approved_opportunities: Mapped[list["InternshipOpportunities"]] = relationship(back_populates="approver")
    advised_placements: Mapped[list["InternshipPlacements"]] = relationship(back_populates="adviser", foreign_keys="InternshipPlacements.adviser_id")
