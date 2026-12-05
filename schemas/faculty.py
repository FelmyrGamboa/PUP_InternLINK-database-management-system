from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class FacultyBase(BaseModel):
    user_id: int = Field(...)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(None, max_length=10, min_length=1)
    department_code: str = Field(..., max_length=10, min_length=1)
    is_coordinator: bool | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class FacultyCreate(FacultyBase):
    pass


class FacultyUpdate(BaseModel):
    user_id: int | None = Field(default=None)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(default=None, max_length=10)
    department_code: str | None = Field(default=None, max_length=10)
    is_coordinator: bool | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class FacultyResponse(BaseModel):
    faculty_no: str
    user_id: int
    user_role: Literal['student', 'faculty', 'company', 'supervisor']
    department_code: str
    is_coordinator: bool

    model_config = ConfigDict(from_attributes=True, extra="forbid")

