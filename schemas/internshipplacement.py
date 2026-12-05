from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class InternshipPlacementBase(BaseModel):
    application_id: int = Field(...)
    adviser_id: str = Field(..., max_length=12, min_length=1)
    supervisor_id: int = Field(...)
    start_date: date = Field(...)
    end_date: date = Field(...)
    required_hours: int = Field(...)
    placement_status: Literal['completed', 'active', 'terminated'] | None = Field(None, max_length=10, min_length=1)
    hours_approved_by: int | None = Field(None)
    hours_approved_at: datetime | None = Field(None)
    confirmed_by: str | None = Field(None, max_length=12)
    confirmed_at: datetime | None = Field(None)
    certificate_no: str | None = Field(None, max_length=50)
    date_issued: date | None = Field(None)
    updated_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class InternshipPlacementCreate(InternshipPlacementBase):
    pass


class InternshipPlacementUpdate(BaseModel):
    application_id: int | None = Field(default=None)
    adviser_id: str | None = Field(default=None, max_length=12)
    supervisor_id: int | None = Field(default=None)
    start_date: date | None = Field(default=None)
    end_date: date | None = Field(default=None)
    required_hours: int | None = Field(default=None)
    placement_status: Literal['completed', 'active', 'terminated'] | None = Field(default=None, max_length=10)
    hours_approved_by: int | None = Field(default=None)
    hours_approved_at: datetime | None = Field(default=None)
    confirmed_by: str | None = Field(default=None, max_length=12)
    confirmed_at: datetime | None = Field(default=None)
    certificate_no: str | None = Field(default=None, max_length=50)
    date_issued: date | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class InternshipPlacementResponse(BaseModel):
    placement_id: int
    application_id: int
    adviser_id: str
    supervisor_id: int
    start_date: date
    end_date: date
    required_hours: int
    placement_status: Literal['completed', 'active', 'terminated']
    hours_approved_by: int | None
    hours_approved_at: datetime | None
    confirmed_by: str | None
    confirmed_at: datetime | None
    certificate_no: str | None
    date_issued: date | None
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

