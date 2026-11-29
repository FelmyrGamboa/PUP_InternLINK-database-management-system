from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

if TYPE_CHECKING:
    from .colleges import Colleges
    from .programs import Programs

class Departments(Base):
    __tablename__ = "departments"

    department_code : Mapped[str] = mapped_column(String(30), primary_key=True)
    department_name : Mapped[str] = mapped_column(String(150), nullable=False)
    college_code : Mapped[str] = mapped_column( 
        String(20), 
        ForeignKey(
            "colleges.college_code", 
            name="fk_department_college", 
            onupdate="CASCADE", 
            ondelete="RESTRICT", 
        ), 
        nullable=False        
    )

    colleges : Mapped["Colleges"] = relationship(back_populates="departments")
    programs : Mapped[list["Programs"]] = relationship(
        back_populates="departments"
    )