"""Item DTOs."""

from __future__ import annotations

import dataclasses
import datetime
import uuid


# ── Input DTOs ──────────────────────────────────────────────────────────────


@dataclasses.dataclass(frozen=True)
class CreateItemInputDTO:
    owner_id: uuid.UUID
    title: str
    description: str = ""


@dataclasses.dataclass(frozen=True)
class GetItemInputDTO:
    item_id: uuid.UUID


@dataclasses.dataclass(frozen=True)
class ListItemsByOwnerInputDTO:
    owner_id: uuid.UUID
    limit: int = 100
    offset: int = 0


@dataclasses.dataclass(frozen=True)
class UpdateItemInputDTO:
    item_id: uuid.UUID
    requester_id: uuid.UUID
    title: str | None = None
    description: str | None = None


@dataclasses.dataclass(frozen=True)
class DeleteItemInputDTO:
    item_id: uuid.UUID
    requester_id: uuid.UUID


# ── Output DTOs ─────────────────────────────────────────────────────────────


@dataclasses.dataclass(frozen=True)
class ItemOutputDTO:
    id: uuid.UUID
    owner_id: uuid.UUID
    title: str
    description: str
    is_published: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
