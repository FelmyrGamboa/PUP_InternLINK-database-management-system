from typing import TYPE_CHECKING
from sqlalchemy import Boolean, Enum, Integer, String, Text, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .student_submissons import StudentSubmissons


class Requirements(Base):
    __tablename__ = "requirements"
    __table_args__ = (UniqueConstraint("requirement_name", name="uq_requirements_name"),)

    requirement_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    requirement_name: Mapped[str] = mapped_column(String(150), nullable=False)
    req_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_mandatory: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("0"))
    phase: Mapped[str] = mapped_column(Enum("before", "during", "after"), nullable=False, server_default=text("'before'"))

    submissions: Mapped[list["StudentSubmissons"]] = relationship(back_populates="requirement")
