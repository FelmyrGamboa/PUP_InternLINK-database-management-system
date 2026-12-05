from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class ProgressReportBase(BaseModel):
    placement_id: int = Field(...)
    report_type: Literal['daily', 'weekly'] | None = Field(None, max_length=6, min_length=1)
    report_date: date | None = Field(None)
    hours_rendered: Decimal | None = Field(None, max_digits=5, decimal_places=2)
    activities: str = Field(...)
    report_status: Literal['pending', 'approved', 'rejected'] | None = Field(None, max_length=8, min_length=1)
    supervisor_remarks: str | None = Field(None)
    reviewed_by: int | None = Field(None)
    reviewed_at: datetime | None = Field(None)
    submitted_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class ProgressReportCreate(ProgressReportBase):
    pass


class ProgressReportUpdate(BaseModel):
    placement_id: int | None = Field(default=None)
    report_type: Literal['daily', 'weekly'] | None = Field(default=None, max_length=6)
    report_date: date | None = Field(default=None)
    hours_rendered: Decimal | None = Field(default=None, max_digits=5, decimal_places=2)
    activities: str | None = Field(default=None)
    report_status: Literal['pending', 'approved', 'rejected'] | None = Field(default=None, max_length=8)
    supervisor_remarks: str | None = Field(default=None)
    reviewed_by: int | None = Field(default=None)
    reviewed_at: datetime | None = Field(default=None)
    submitted_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class ProgressReportResponse(BaseModel):
    report_id: int
    placement_id: int
    report_type: Literal['daily', 'weekly']
    report_date: date
    hours_rendered: Decimal | None
    activities: str
    report_status: Literal['pending', 'approved', 'rejected']
    supervisor_remarks: str | None
    reviewed_by: int | None
    reviewed_at: datetime | None
    submitted_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

