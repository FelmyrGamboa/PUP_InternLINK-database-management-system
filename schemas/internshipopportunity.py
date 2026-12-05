from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class InternshipOpportunityBase(BaseModel):
    company_id: int = Field(...)
    supervisor_id: int | None = Field(None)
    reviewed_by: str | None = Field(None, max_length=12)
    review_remarks: str | None = Field(None)
    title: str = Field(..., max_length=100, min_length=1)
    opp_description: str | None = Field(None)
    qualifications: str | None = Field(None)
    skills: str | None = Field(None)
    responsibilities: str | None = Field(None)
    slots: int = Field(...)
    required_hours: int | None = Field(None)
    location: str | None = Field(None, max_length=150)
    work_mode: Literal['onsite', 'remote', 'hybrid'] | None = Field(None, max_length=6, min_length=1)
    target_programs: dict[str, Any] | None = Field(None)
    application_deadline: date | None = Field(None)
    opp_status: Literal['pending_company', 'pending_coordinator', 'approved', 'active', 'filled', 'deactivated', 'rejected'] | None = Field(None, max_length=19, min_length=1)
    created_at: datetime | None = Field(None)
    updated_at: datetime | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class InternshipOpportunityCreate(InternshipOpportunityBase):
    pass


class InternshipOpportunityUpdate(BaseModel):
    company_id: int | None = Field(default=None)
    supervisor_id: int | None = Field(default=None)
    reviewed_by: str | None = Field(default=None, max_length=12)
    review_remarks: str | None = Field(default=None)
    title: str | None = Field(default=None, max_length=100)
    opp_description: str | None = Field(default=None)
    qualifications: str | None = Field(default=None)
    skills: str | None = Field(default=None)
    responsibilities: str | None = Field(default=None)
    slots: int | None = Field(default=None)
    required_hours: int | None = Field(default=None)
    location: str | None = Field(default=None, max_length=150)
    work_mode: Literal['onsite', 'remote', 'hybrid'] | None = Field(default=None, max_length=6)
    target_programs: dict[str, Any] | None = Field(default=None)
    application_deadline: date | None = Field(default=None)
    opp_status: Literal['pending_company', 'pending_coordinator', 'approved', 'active', 'filled', 'deactivated', 'rejected'] | None = Field(default=None, max_length=19)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class InternshipOpportunityResponse(BaseModel):
    opportunity_id: int
    company_id: int
    supervisor_id: int | None
    reviewed_by: str | None
    review_remarks: str | None
    title: str
    opp_description: str | None
    qualifications: str | None
    skills: str | None
    responsibilities: str | None
    slots: int
    required_hours: int | None
    location: str | None
    work_mode: Literal['onsite', 'remote', 'hybrid']
    target_programs: dict[str, Any] | None
    application_deadline: date | None
    opp_status: Literal['pending_company', 'pending_coordinator', 'approved', 'active', 'filled', 'deactivated', 'rejected']
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

