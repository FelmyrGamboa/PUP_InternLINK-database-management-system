from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class UserBase(BaseModel):
    email: str = Field(..., max_length=150, min_length=1)
    password_hash: str = Field(..., max_length=255, min_length=1)
    first_name: str = Field(..., max_length=100, min_length=1)
    last_name: str = Field(..., max_length=100, min_length=1)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] = Field(..., max_length=10, min_length=1)
    account_status: Literal['pending', 'active', 'inactive', 'suspended'] = Field(..., max_length=9, min_length=1)
    must_change_password: bool = Field(...)
    token_hash: str | None = Field(None, max_length=255)
    token_expires_at: datetime | None = Field(None)
    created_at: datetime = Field(...)
    updated_at: datetime = Field(...)

    model_config = ConfigDict(extra="forbid")


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    email: str | None = Field(default=None, max_length=150)
    password_hash: str | None = Field(default=None, max_length=255)
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    user_role: Literal['student', 'faculty', 'company', 'supervisor'] | None = Field(default=None, max_length=10)
    account_status: Literal['pending', 'active', 'inactive', 'suspended'] | None = Field(default=None, max_length=9)
    must_change_password: bool | None = Field(default=None)
    token_hash: str | None = Field(default=None, max_length=255)
    token_expires_at: datetime | None = Field(default=None)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)

    model_config = ConfigDict(extra="forbid")


class UserResponse(BaseModel):
    user_id: int
    email: str
    password_hash: str
    first_name: str
    last_name: str
    user_role: Literal['student', 'faculty', 'company', 'supervisor']
    account_status: Literal['pending', 'active', 'inactive', 'suspended']
    must_change_password: bool
    token_hash: str | None
    token_expires_at: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, extra="forbid")

