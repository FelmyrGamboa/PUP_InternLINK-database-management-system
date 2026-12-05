from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class DepartmentBase(BaseModel):
    department_name: str = Field(..., max_length=150, min_length=1)
    college_code: str = Field(..., max_length=10, min_length=1)

    model_config = ConfigDict(extra="forbid")


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(BaseModel):
    department_name: str | None = Field(default=None, max_length=150)
    college_code: str | None = Field(default=None, max_length=10)

    model_config = ConfigDict(extra="forbid")


class DepartmentResponse(BaseModel):
    department_code: str
    department_name: str
    college_code: str

    model_config = ConfigDict(from_attributes=True, extra="forbid")

