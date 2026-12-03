from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, CHAR, ForeignKey, Integer, String, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .faculties import Faculties
    from .programs import Programs
    from .students import Students


class SectionAssignments(Base):
    __tablename__ = "section_assignments"
    __table_args__ = (
        UniqueConstraint("program_code", "year_level", "section", name="uq_section_one_adviser"),
        UniqueConstraint("program_code", "year_level", "section", "faculty_no", name="uq_section_with_adviser"),
        CheckConstraint("year_level BETWEEN 1 AND 4", name="chk_section_assign_year"),
    )

    assignment_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    faculty_no: Mapped[str] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_section_assign_faculty"), nullable=False)
    program_code: Mapped[str] = mapped_column(ForeignKey("programs.program_code", name="fk_section_assign_program"), nullable=False)
    year_level: Mapped[int] = mapped_column(Integer, nullable=False)
    section: Mapped[str] = mapped_column(String(10), nullable=False)
    assigned_by: Mapped[str | None] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_section_assign_by"))
    assigned_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    faculty: Mapped["Faculties"] = relationship(foreign_keys=[faculty_no])
    assigner: Mapped["Faculties | None"] = relationship(foreign_keys=[assigned_by])
    program: Mapped["Programs"] = relationship()
