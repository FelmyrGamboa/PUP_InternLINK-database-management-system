from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class EvaluationBase(BaseModel):
    placement_id: int = Field(...)
    evaluator_id: int = Field(...)
    evaluator_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(None, max_length=10, min_length=1)
    evaluation_type: Literal['company', 'adviser'] | None = Field(None, max_length=7, min_length=1)
    score: int = Field(...)
    comments: str | None = Field(None)
    date_evaluated: date | None = Field(None)

    model_config = ConfigDict(extra="forbid")


class EvaluationCreate(EvaluationBase):
    pass


class EvaluationUpdate(BaseModel):
    placement_id: int | None = Field(default=None)
    evaluator_id: int | None = Field(default=None)
    evaluator_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(default=None, max_length=10)
    evaluation_type: Literal['company', 'adviser'] | None = Field(default=None, max_length=7)
    score: int | None = Field(default=None)
    comments: str | None = Field(default=None)
    date_evaluated: date | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class EvaluationResponse(BaseModel):
    evaluation_id: int
    placement_id: int
    evaluator_id: int
    evaluator_role: Literal['student', 'faculty', 'company', 'supervisor']
    evaluation_type: Literal['company', 'adviser']
    score: int
    comments: str | None
    date_evaluated: date

    model_config = ConfigDict(from_attributes=True, extra="forbid")

