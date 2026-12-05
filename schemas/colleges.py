from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class CollegeBase(BaseModel):
    college_name: str | None = Field(None, max_length=150)

    model_config = ConfigDict(extra="forbid")


class CollegeCreate(CollegeBase):
    pass


class CollegeUpdate(BaseModel):
    college_name: str | None = Field(default=None, max_length=150)

    model_config = ConfigDict(extra="forbid")


class CollegeResponse(BaseModel):
    college_code: str
    college_name: str | None

    model_config = ConfigDict(from_attributes=True, extra="forbid")

