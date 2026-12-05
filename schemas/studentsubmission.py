from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class StudentSubmissionBase(BaseModel):
    student_no: str = Field(..., max_length=12, min_length=1)
    requirement_id: int = Field(...)
    file_path: str = Field(..., max_length=255, min_length=1)
    date_submitted: date | None = Field(None)
    submission_status: Literal['pending', 'accepted', 'rejected'] | None = Field(None, max_length=8, min_length=1)
    remarks: str | None = Field(None)
    reviewed_by: str | None = Field(None, max_length=12)
    updated_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class StudentSubmissionCreate(StudentSubmissionBase):
    pass


class StudentSubmissionUpdate(BaseModel):
    student_no: str | None = Field(default=None, max_length=12)
    requirement_id: int | None = Field(default=None)
    file_path: str | None = Field(default=None, max_length=255)
    date_submitted: date | None = Field(default=None)
    submission_status: Literal['pending', 'accepted', 'rejected'] | None = Field(default=None, max_length=8)
    remarks: str | None = Field(default=None)
    reviewed_by: str | None = Field(default=None, max_length=12)
    updated_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class StudentSubmissionResponse(BaseModel):
    submission_id: int
    student_no: str
    requirement_id: int
    file_path: str
    date_submitted: date
    submission_status: Literal['pending', 'accepted', 'rejected']
    remarks: str | None
    reviewed_by: str | None
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

