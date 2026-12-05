from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class CompanyBase(BaseModel):
    company_name: str = Field(..., max_length=150, min_length=1)
    address: str = Field(..., max_length=200, min_length=1)
    contact_email: str = Field(..., max_length=100, min_length=1)
    moa_start: date = Field(...)
    moa_end: date = Field(...)
    contact_no: str | None = Field(None, max_length=20)
    moa_file_path: str | None = Field(None, max_length=255)
    is_active: bool | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    company_name: str | None = Field(default=None, max_length=150)
    address: str | None = Field(default=None, max_length=200)
    contact_email: str | None = Field(default=None, max_length=100)
    moa_start: date | None = Field(default=None)
    moa_end: date | None = Field(default=None)
    contact_no: str | None = Field(default=None, max_length=20)
    moa_file_path: str | None = Field(default=None, max_length=255)
    is_active: bool | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class CompanyResponse(BaseModel):
    company_id: int
    company_name: str
    address: str
    contact_email: str
    moa_start: date
    moa_end: date
    contact_no: str | None
    moa_file_path: str | None
    is_active: bool

    model_config = ConfigDict(from_attributes=True, extra="forbid")

