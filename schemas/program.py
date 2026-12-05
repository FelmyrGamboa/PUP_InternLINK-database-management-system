from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class ProgramBase(BaseModel):
    program_name: str = Field(..., max_length=150, min_length=1)
    department_code: str = Field(..., max_length=10, min_length=1)

    model_config = ConfigDict(extra="forbid")


class ProgramCreate(ProgramBase):
    pass


class ProgramUpdate(BaseModel):
    program_name: str | None = Field(default=None, max_length=150)
    department_code: str | None = Field(default=None, max_length=10)

    model_config = ConfigDict(extra="forbid")


class ProgramResponse(BaseModel):
    program_code: str
    program_name: str
    department_code: str

    model_config = ConfigDict(from_attributes=True, extra="forbid")

