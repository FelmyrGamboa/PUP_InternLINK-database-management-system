from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, Enum, ForeignKey, ForeignKeyConstraint, Integer, Text, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .internship_placements import InternshipPlacements
    from .users import Users


class Evaluations(Base):
    __tablename__ = "evaluations"
    __table_args__ = (
        UniqueConstraint("placement_id", "evaluation_type", name="uq_evals_placement_type"),
        ForeignKeyConstraint(["evaluator_id", "evaluator_role"], ["users.user_id", "users.user_role"], name="fk_evals_evaluator"),
        CheckConstraint("((evaluation_type = 'company' AND evaluator_role = 'supervisor') OR (evaluation_type = 'adviser' AND evaluator_role = 'faculty'))", name="chk_eval_role_type"),
        CheckConstraint("score BETWEEN 1 AND 100", name="chk_eval_score"),
    )

    evaluation_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    placement_id: Mapped[int] = mapped_column(ForeignKey("internship_placements.placement_id", name="fk_evals_placement"), nullable=False)
    evaluator_id: Mapped[int] = mapped_column(Integer, nullable=False)
    evaluator_role: Mapped[str] = mapped_column(Enum("student", "faculty", "company", "supervisor"), nullable=False, server_default=text("'supervisor'"))
    evaluation_type: Mapped[str] = mapped_column(Enum("company", "adviser"), nullable=False, server_default=text("'company'"))
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    comments: Mapped[str | None] = mapped_column(Text)
    date_evaluated: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))

    placement: Mapped["InternshipPlacements"] = relationship(back_populates="evaluations")
    evaluator: Mapped["Users"] = relationship()
