from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class RequirementBase(BaseModel):
    requirement_name: str = Field(..., max_length=150, min_length=1)
    req_description: str | None = Field(None)
    is_mandatory: bool | None = Field(None)
    phase: Literal['before', 'during', 'after'] | None = Field(None, max_length=6, min_length=1)

    model_config = ConfigDict(extra="forbid")


class RequirementCreate(RequirementBase):
    pass


class RequirementUpdate(BaseModel):
    requirement_name: str | None = Field(default=None, max_length=150)
    req_description: str | None = Field(default=None)
    is_mandatory: bool | None = Field(default=None)
    phase: Literal['before', 'during', 'after'] | None = Field(default=None, max_length=6)

    model_config = ConfigDict(extra="forbid")


class RequirementResponse(BaseModel):
    requirement_id: int
    requirement_name: str
    req_description: str | None
    is_mandatory: bool
    phase: Literal['before', 'during', 'after']

    model_config = ConfigDict(from_attributes=True, extra="forbid")

