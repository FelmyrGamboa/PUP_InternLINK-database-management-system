from typing import TYPE_CHECKING
from sqlalchemy import CHAR, ForeignKey, Boolean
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

    faculty_no : Mapped[str] = mapped_column(CHAR(12), primary_key=True)
    user_id : Mapped[int] = mapped_column(
        ForeignKey("users.user_id", name="fk_faculty_users"), 
        nullable=False, unique=True
    )
    department_code : Mapped[str] = mapped_column(
        ForeignKey("departments.department_code", name="fk_faculty_departments"), 
        nullable=False, 
    )
    is_coordinator : Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default='0'
    )
    user: Mapped["Users"] = relationship(back_populates="faculty")

    department: Mapped["Departments"] = relationship(back_populates="faculties")
    approved_opportunities: Mapped[list["InternshipOpportunities"]] = relationship(back_populates="approver")
    advised_placements: Mapped[list["InternshipPlacements"]] = relationship(back_populates="adviser")
    evaluations: Mapped[list["Evaluations"]] = relationship(back_populates="evaluator")
