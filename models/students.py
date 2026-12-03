from typing import TYPE_CHECKING

from sqlalchemy import CHAR, CheckConstraint, Enum, ForeignKey, ForeignKeyConstraint, Integer, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .users import Users
    from .programs import Programs
    from .faculties import Faculties
    from .applications import Applications
    from .student_submissons import StudentSubmissons


class Students(Base):
    __tablename__ = "students"
    __table_args__ = (
        ForeignKeyConstraint(["user_id", "user_role"], ["users.user_id", "users.user_role"], name="fk_students_users"),
        ForeignKeyConstraint(["program_code", "year_level", "section", "adviser_id"], ["section_assignments.program_code", "section_assignments.year_level", "section_assignments.section", "section_assignments.faculty_no"], name="fk_students_section_adviser"),
        CheckConstraint("contact_no IS NULL OR REGEXP_LIKE(contact_no, '^[0-9]{11}$')", name="chk_students_contact"),
        CheckConstraint("REGEXP_LIKE(student_no, '^[0-9]{12}$')", name="chk_students_no"),
        CheckConstraint("user_role = 'student'", name="chk_students_role"),
        CheckConstraint("year_level BETWEEN 1 AND 4", name="chk_students_year"),
        UniqueConstraint("user_id", name="uq_students_user_id"),
    )

    student_no: Mapped[str] = mapped_column(CHAR(12), primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    user_role: Mapped[str] = mapped_column(Enum("student", "faculty", "company", "supervisor"), nullable=False, server_default=text("'student'"))
    adviser_id: Mapped[str | None] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_students_adviser"))
    program_code: Mapped[str] = mapped_column(ForeignKey("programs.program_code", name="fk_students_programs"), nullable=False)
    year_level: Mapped[int] = mapped_column(Integer, nullable=False)
    section: Mapped[str] = mapped_column(String(10), nullable=False)
    contact_no: Mapped[str | None] = mapped_column(CHAR(11))

    user: Mapped["Users"] = relationship(back_populates="student")
    adviser: Mapped["Faculties | None"] = relationship()
    program: Mapped["Programs"] = relationship(back_populates="students")
    applications: Mapped[list["Applications"]] = relationship(back_populates="student")
    submissions: Mapped[list["StudentSubmissons"]] = relationship(back_populates="student")
