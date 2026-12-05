from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class ApplicationBase(BaseModel):
    student_no: str = Field(..., max_length=12, min_length=1)
    opportunity_id: int = Field(...)
    date_applied: date | None = Field(None)
    application_status: Literal['accepted', 'pending', 'rejected', 'withdrawn'] | None = Field(None, max_length=9, min_length=1)
    decided_by: int | None = Field(None)
    decision_remarks: str | None = Field(None)
    decided_at: datetime | None = Field(None)
    updated_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationUpdate(BaseModel):
    student_no: str | None = Field(default=None, max_length=12)
    opportunity_id: int | None = Field(default=None)
    date_applied: date | None = Field(default=None)
    application_status: Literal['accepted', 'pending', 'rejected', 'withdrawn'] | None = Field(default=None, max_length=9)
    decided_by: int | None = Field(default=None)
    decision_remarks: str | None = Field(default=None)
    decided_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class ApplicationResponse(BaseModel):
    application_id: int
    student_no: str
    opportunity_id: int
    date_applied: date
    application_status: Literal['accepted', 'pending', 'rejected', 'withdrawn']
    decided_by: int | None
    decision_remarks: str | None
    decided_at: datetime | None
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

