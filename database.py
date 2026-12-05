import os 

from dotenv import load_dotenv
from urllib.parse import quote_plus
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# if you have a one liner url which includes all
# DATABASE_URL = os.environ["DATABASE_URL"]

# if you have separate credentials to be combined for the url
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)

engine = create_engine(DATABASE_URL, echo=False)
session_local = sessionmaker(bind=engine)

class Base(DeclarativeBase): 
    pass

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


# class Base (DeclarativeBase): 

#     @classmethod 
#     def get_all(cls, session: Session):
#         return session.scalars(select(cls)).all()
#         # colleges = session.scalars(select(cls)).all()
#         # return [
#         #     college.to_dict()
#         #     for college in colleges
#         # ]

#     @classmethod
#     def get_by_code(cls, session: Session, college_code: str):
#         # Kept for the existing college CRUD flow. For other models, use
#         # get_by_primary_key() so callers do not need a college-specific field.
#         return cls.get_by_primary_key(session, college_code)

#     @classmethod
#     def get_by_primary_key(cls, session: Session, value):
#         primary_key = cls.__mapper__.primary_key
#         if len(primary_key) != 1:
#             raise ValueError(f"{cls.__name__} has a composite primary key")
#         return session.scalars(select(cls).where(primary_key[0] == value)).first()
#         # selected_college = selected_college = session.scalars(
#         #     select(cls).where(cls.college_code == college_code)
#         # ).first()

#         # if selected_college is None: 
#         #     return None

#         # # return selected_college.to_dict()
#         # return selected_college

#     @classmethod 
#     def create(cls, session: Session, **kwargs):
#         record = cls(**kwargs)

#         session.add(record)
#         session.commit()
#         session.refresh(record)
#         return record
#         # college = cls(
#         #     college_code= college_code, 
#         #     college_name= college_name
#         # )

#         # session.add(college)
#         # session.commit()
#         # session.refresh(college)

#         # return college.to_dict()

#     def update(self, session: Session, **kwargs):
#         for field, value in kwargs.items():
#             if field not in self.__table__.columns:
#                 raise ValueError(f"Unknown field for {type(self).__name__}: {field}")
#             setattr(self, field, value)
#         session.commit()
#         session.refresh(self)
#         return self
#         # self.college_code = college_code
#         # self.college_name = college_name
#         # session.commit()
#         # session.refresh(self)

#     def delete(self, session: Session):
#         session.delete(self)
#         session.commit()

#     def to_dict(self):
#         return {
#             column.name: getattr(self, column.name)
#             for column in self.__table__.columns
#         }
