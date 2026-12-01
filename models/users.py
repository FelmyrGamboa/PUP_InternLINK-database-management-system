from typing import TYPE_CHECKING
from sqlalchemy import String, Integer, Enum, TIMESTAMP, text
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

if TYPE_CHECKING:
    from .students import Students
    from .faculties import Faculties
    from .company_supervisors import CompanySupervisors


class Users(Base):
    __tablename__ = "users"

    user_id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email : Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    password_hash : Mapped[str] = mapped_column(String(255), nullable=False)
    first_name : Mapped[str] = mapped_column(String(100), nullable=False)
    last_name : Mapped[str] = mapped_column(String(100), nullable=False)
    user_role : Mapped[str] = mapped_column(Enum("student","faculty","supervisor"), nullable=False, server_default=text("'student'"))
    account_status : Mapped[str] = mapped_column(Enum("active","inactive","suspended"), nullable=False, server_default=text("'active'"))
    created_at : Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    student: Mapped["Students | None"] = relationship(back_populates="user", uselist=False)
    faculty: Mapped["Faculties | None"] = relationship(back_populates="user", uselist=False)
    company_supervisor: Mapped["CompanySupervisors | None"] = relationship(back_populates="user", uselist=False)
