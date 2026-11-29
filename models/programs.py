from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING: 
    from .departments import Departments
    from .colleges import Colleges

from database import Base


class Programs(Base):
    __tablename__ = "programs"

    program_code: Mapped[str] = mapped_column(String(30), primary_key=True)
    program_name: Mapped[str] = mapped_column(String(200), nullable=False)
    department_code: Mapped[str] = mapped_column(
        String(30),
        ForeignKey(
            "departments.department_code",
            name="fk_program_department",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    departments: Mapped["Departments"] = relationship(back_populates="programs")