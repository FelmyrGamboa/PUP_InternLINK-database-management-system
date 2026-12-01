from typing import TYPE_CHECKING
from sqlalchemy import CHAR, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING: 
    from .departments import Departments
    from .students import Students

from database import Base


class Programs(Base):
    __tablename__ = "programs"

    program_code: Mapped[str] = mapped_column(CHAR(10), primary_key=True)
    program_name: Mapped[str] = mapped_column(String(150), nullable=False)
    department_code: Mapped[str] = mapped_column(
        CHAR(10),
        ForeignKey(
            "departments.department_code",
            name="fk_department_code",
        ),
        nullable=False,
    )

    departments: Mapped["Departments"] = relationship(back_populates="programs")
    students: Mapped[list["Students"]] = relationship(back_populates="program")
