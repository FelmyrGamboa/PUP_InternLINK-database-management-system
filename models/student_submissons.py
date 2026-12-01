from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, Enum, ForeignKey, Integer, String, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .requirements import Requirements


class StudentSubmissons(Base):
    # Keep the table spelling from the SQL dump for compatibility.
    __tablename__ = "student_submissons"

    submission_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_no: Mapped[str] = mapped_column(ForeignKey("students.student_no", name="fk_submissions_student"), nullable=False)
    requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.requirement_id", name="fk_submissions_requirement"), nullable=False)
    file_path: Mapped[str] = mapped_column(String(255), nullable=False)
    date_submitted: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))
    submission_status: Mapped[str] = mapped_column(
        Enum("completed", "accepted", "pending", "rejected"), nullable=False, server_default=text("'pending'")
    )

    student: Mapped["Students"] = relationship(back_populates="submissions")
    requirement: Mapped["Requirements"] = relationship(back_populates="submissions")
