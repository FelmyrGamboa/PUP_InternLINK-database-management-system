from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class StudentBase(BaseModel):
    user_id: int = Field(...)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(None, max_length=10, min_length=1)
    adviser_id: str | None = Field(None, max_length=12)
    program_code: str = Field(..., max_length=10, min_length=1)
    year_level: int = Field(...)
    section: str = Field(..., max_length=10, min_length=1)
    contact_no: str | None = Field(None, max_length=11)

    model_config = ConfigDict(extra="forbid")


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    user_id: int | None = Field(default=None)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(default=None, max_length=10)
    adviser_id: str | None = Field(default=None, max_length=12)
    program_code: str | None = Field(default=None, max_length=10)
    year_level: int | None = Field(default=None)
    section: str | None = Field(default=None, max_length=10)
    contact_no: str | None = Field(default=None, max_length=11)

    model_config = ConfigDict(extra="forbid")


class StudentResponse(BaseModel):
    student_no: str
    user_id: int
    user_role: Literal['student', 'faculty', 'company', 'supervisor']
    adviser_id: str | None
    program_code: str
    year_level: int
    section: str
    contact_no: str | None

    model_config = ConfigDict(from_attributes=True, extra="forbid")

