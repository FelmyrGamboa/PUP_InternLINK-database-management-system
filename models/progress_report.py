from datetime import date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Date, Enum, ForeignKey, Integer, Numeric, Text, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .internship_placements import InternshipPlacements


class ProgressReport(Base):
    __tablename__ = "progress_reports"
    __table_args__ = (
        UniqueConstraint("placement_id", "report_type", "report_date", name="uq_reports_placement_type_date"),
        CheckConstraint("((report_type = 'daily' AND hours_rendered IS NOT NULL AND hours_rendered > 0 AND hours_rendered <= 24) OR (report_type = 'weekly' AND hours_rendered IS NULL))", name="chk_reports_hours"),
        CheckConstraint("(report_type = 'daily' OR WEEKDAY(report_date) = 0)", name="chk_reports_monday"),
        CheckConstraint("(report_status = 'pending' OR reviewed_by IS NOT NULL)", name="chk_reports_reviewed"),
    )

    report_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    placement_id: Mapped[int] = mapped_column(ForeignKey("internship_placements.placement_id", name="fk_reports_placement"), nullable=False)
    report_type: Mapped[str] = mapped_column(Enum("daily", "weekly"), nullable=False, server_default=text("'daily'"))
    report_date: Mapped[date] = mapped_column(Date, nullable=False, server_default=text("(curdate())"))
    hours_rendered: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    activities: Mapped[str] = mapped_column(Text, nullable=False)
    report_status: Mapped[str] = mapped_column(Enum("pending", "approved", "rejected"), nullable=False, server_default=text("'pending'"))
    supervisor_remarks: Mapped[str | None] = mapped_column(Text)
    reviewed_by: Mapped[int | None] = mapped_column(ForeignKey("company_supervisors.supervisor_id", name="fk_reports_reviewer"))
    reviewed_at: Mapped[datetime | None] = mapped_column()
    submitted_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    placement: Mapped["InternshipPlacements"] = relationship(back_populates="progress_reports")
