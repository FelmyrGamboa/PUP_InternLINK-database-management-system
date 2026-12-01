from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Date, Integer, Numeric, Text, text
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class ProgressReport(Base):
    # The SQL schema uses the singular table name and does not declare a
    # foreign key or auto-increment behavior for report_id.
    __tablename__ = "progress_report"
    __table_args__ = (CheckConstraint("hours_rendered >= 0", name="chk_progress_report_hours"),)

    report_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False)
    placement_id: Mapped[int] = mapped_column(Integer, nullable=False)
    report_date: Mapped[date | None] = mapped_column(Date, nullable=True, server_default=text("(curdate())"))
    hours_rendered: Mapped[Decimal] = mapped_column(Numeric(10, 0), nullable=False)
    activities: Mapped[str] = mapped_column(Text, nullable=False)
