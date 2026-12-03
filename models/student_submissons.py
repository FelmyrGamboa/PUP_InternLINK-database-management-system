from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Date, Enum, ForeignKey, Integer, String, Text, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .requirements import Requirements


class StudentSubmissons(Base):
    __tablename__ = "student_submissions"
    __table_args__ = (UniqueConstraint("student_no", "requirement_id", name="uq_submissions_student_req"),)

    submission_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_no: Mapped[str] = mapped_column(ForeignKey("students.student_no", name="fk_submissions_student"), nullable=False)
    requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.requirement_id", name="fk_submissions_requirement"), nullable=False)
    file_path: Mapped[str] = mapped_column(String(255), nullable=False)
    date_submitted: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))
    submission_status: Mapped[str] = mapped_column(Enum("pending", "accepted", "rejected"), nullable=False, server_default=text("'pending'"))
    remarks: Mapped[str | None] = mapped_column(Text)
    reviewed_by: Mapped[str | None] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_submissions_reviewer"))
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"), onupdate=text("CURRENT_TIMESTAMP"))

    student: Mapped["Students"] = relationship(back_populates="submissions")
    requirement: Mapped["Requirements"] = relationship(back_populates="submissions")
