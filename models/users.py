from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, DateTime, Enum, Integer, String, TIMESTAMP, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .faculties import Faculties
    from .company_supervisors import CompanySupervisors


class Users(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("email LIKE '%_@_%._%'", name="chk_users_email"),
        UniqueConstraint("email", name="uq_users_email"),
        UniqueConstraint("user_id", "user_role", name="uq_users_id_role"),
    )

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(150), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    user_role: Mapped[str] = mapped_column(Enum("student", "faculty", "company", "supervisor"), nullable=False, server_default=text("'student'"))
    account_status: Mapped[str] = mapped_column(Enum("pending", "active", "inactive", "suspended"), nullable=False, server_default=text("'pending'"))
    must_change_password: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("1"))
    token_hash: Mapped[str | None] = mapped_column(String(255))
    token_expires_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"), onupdate=text("CURRENT_TIMESTAMP"))

    student: Mapped["Students | None"] = relationship(back_populates="user", uselist=False)
    faculty: Mapped["Faculties | None"] = relationship(back_populates="user", uselist=False)
    company_supervisor: Mapped["CompanySupervisors | None"] = relationship(back_populates="user", uselist=False)
