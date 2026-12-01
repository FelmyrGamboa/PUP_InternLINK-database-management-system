from typing import TYPE_CHECKING
from sqlalchemy import CHAR, String, select
from sqlalchemy.orm import Mapped, mapped_column, relationship, Session
from database import Base

if TYPE_CHECKING:
    from .departments import Departments

class Colleges(Base): 
    __tablename__ = "colleges"

    college_code : Mapped[str] = mapped_column(CHAR(10), primary_key=True)
    college_name : Mapped[str | None] = mapped_column(String(150), nullable=True)
    departments : Mapped[list["Departments"]] = relationship(
        back_populates="colleges"
    )

    # @classmethod 
    # def create(cls, session: Session, college_code: str, college_name: str):
    #     college = cls(
    #         college_code= college_code, 
    #         college_name= college_name
    #     )

    #     session.add(college)
    #     session.commit()
    #     session.refresh(college)

    #     return college.to_dict()

    # @classmethod 
    # def get_all(cls, session: Session):
    #     colleges = session.scalars(select(cls)).all()
    #     return [
    #         college.to_dict()
    #         for college in colleges
    #     ]

    # @classmethod
    # def get_by_code(cls, session: Session, college_code: str):
    #     selected_college = selected_college = session.scalars(
    #         select(cls).where(cls.college_code == college_code)
    #     ).first()

    #     if selected_college is None: 
    #         return None

    #     # return selected_college.to_dict()
    #     return selected_college

    # def update(self, session: Session, college_code: str = None, college_name: str = None):
    #     self.college_code = college_code
    #     self.college_name = college_name
    #     session.commit()
    #     session.refresh(self)

    #     return self

    # def delete(self, session: Session):
    #     session.delete(self)
    #     session.commit()
