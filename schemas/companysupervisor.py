from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class CompanySupervisorBase(BaseModel):
    user_id: int = Field(...)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(None, max_length=10, min_length=1)
    company_id: int = Field(...)
    first_name: str = Field(..., max_length=100, min_length=1)
    last_name: str = Field(..., max_length=100, min_length=1)
    company_position: str = Field(..., max_length=100, min_length=1)
    company_department: str = Field(..., max_length=100, min_length=1)
    is_active: bool | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class CompanySupervisorCreate(CompanySupervisorBase):
    pass


class CompanySupervisorUpdate(BaseModel):
    user_id: int | None = Field(default=None)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(default=None, max_length=10)
    company_id: int | None = Field(default=None)
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    company_position: str | None = Field(default=None, max_length=100)
    company_department: str | None = Field(default=None, max_length=100)
    is_active: bool | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class CompanySupervisorResponse(BaseModel):
    supervisor_id: int
    user_id: int
    user_role: Literal['student', 'faculty', 'company', 'supervisor']
    company_id: int
    first_name: str
    last_name: str
    company_position: str
    company_department: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True, extra="forbid")

