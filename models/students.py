from typing import TYPE_CHECKING
from sqlalchemy import CHAR, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .users import Users
    from .programs import Programs
    from .applications import Applications
    from .student_submissons import StudentSubmissons


class Students(Base):
    __tablename__ = "students"

    student_no: Mapped[str] = mapped_column(CHAR(12), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id", name="fk_students_users"), nullable=False, unique=True)
    program_code: Mapped[str] = mapped_column(ForeignKey("programs.program_code", name="fk_students_programs"), nullable=False)
    year_level: Mapped[int] = mapped_column(Integer, nullable=False)
    section: Mapped[str] = mapped_column(String(10), nullable=False)
    contact_no: Mapped[str] = mapped_column(CHAR(11), nullable=False)

    user: Mapped["Users"] = relationship(back_populates="student")
    program: Mapped["Programs"] = relationship(back_populates="students")
    applications: Mapped[list["Applications"]] = relationship(back_populates="student")
    submissions: Mapped[list["StudentSubmissons"]] = relationship(back_populates="student")
