"""Pydantic schemas for Item HTTP endpoints."""

from __future__ import annotations

import datetime
import uuid

from pydantic import BaseModel, Field


class CreateItemRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["My first item"])
    description: str = Field("", max_length=2000, examples=["A short description"])


class ItemResponse(BaseModel):
    id: uuid.UUID
    owner_id: uuid.UUID
    title: str
    description: str
    is_published: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime

    model_config = {"from_attributes": True}
