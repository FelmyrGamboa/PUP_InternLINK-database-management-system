from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, ForeignKey, Integer, Text, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .internship_placements import InternshipPlacements
    from .faculties import Faculties


class Evaluations(Base):
    __tablename__ = "evaluations"
    __table_args__ = (CheckConstraint("score BETWEEN 1 AND 100", name="chk_eval_score"),)

    evaluation_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    placement_id: Mapped[int] = mapped_column(ForeignKey("internship_placements.placement_id", name="fk_evals_placement"), nullable=False)
    evaluator_id: Mapped[str] = mapped_column(ForeignKey("faculties.faculty_no", name="fk_evals_supervisor"), nullable=False, server_default=text("''"))
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    comments: Mapped[str | None] = mapped_column(Text, nullable=True)
    date_evaluated: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))

    placement: Mapped["InternshipPlacements"] = relationship(back_populates="evaluations")
    evaluator: Mapped["Faculties"] = relationship(back_populates="evaluations")
