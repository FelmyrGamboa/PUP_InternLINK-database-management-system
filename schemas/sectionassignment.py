from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class SectionAssignmentBase(BaseModel):
    faculty_no: str = Field(..., max_length=12, min_length=1)
    program_code: str = Field(..., max_length=10, min_length=1)
    year_level: int = Field(...)
    section: str = Field(..., max_length=10, min_length=1)
    assigned_by: str | None = Field(None, max_length=12)
    assigned_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class SectionAssignmentCreate(SectionAssignmentBase):
    pass


class SectionAssignmentUpdate(BaseModel):
    faculty_no: str | None = Field(default=None, max_length=12)
    program_code: str | None = Field(default=None, max_length=10)
    year_level: int | None = Field(default=None)
    section: str | None = Field(default=None, max_length=10)
    assigned_by: str | None = Field(default=None, max_length=12)
    assigned_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class SectionAssignmentResponse(BaseModel):
    assignment_id: int
    faculty_no: str
    program_code: str
    year_level: int
    section: str
    assigned_by: str | None
    assigned_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

