"""Pydantic schemas for User HTTP endpoints.

These are interface-layer concerns only — request validation and
response serialisation.  They are NOT the same as application DTOs.
"""

from __future__ import annotations

import datetime
import uuid

from pydantic import BaseModel, EmailStr, Field, field_validator


# ── Request schemas ──────────────────────────────────────────────────────────


class CreateUserRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, examples=["alice"])
    email: EmailStr = Field(..., examples=["alice@example.com"])
    password: str = Field(..., min_length=8, examples=["s3cr3tP@ss"])

    @field_validator("username")
    @classmethod
    def username_no_spaces(cls, v: str) -> str:
        if " " in v:
            raise ValueError("Username must not contain spaces.")
        return v


# ── Response schemas ─────────────────────────────────────────────────────────


class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    email: str
    is_active: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime

    model_config = {"from_attributes": True}
