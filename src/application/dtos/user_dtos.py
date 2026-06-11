"""User DTOs.

Input and output data-transfer objects for user-related use cases.
Pure dataclasses — no framework coupling, no ORM annotations.
"""

from __future__ import annotations

import dataclasses
import datetime
import uuid


# ── Input DTOs ──────────────────────────────────────────────────────────────


@dataclasses.dataclass(frozen=True)
class CreateUserInputDTO:
    """Input for CreateUserUseCase."""

    username: str
    email: str
    password: str  # plain-text; the use case hands this to PasswordService


@dataclasses.dataclass(frozen=True)
class GetUserInputDTO:
    """Input for GetUserUseCase — look up by UUID."""

    user_id: uuid.UUID


@dataclasses.dataclass(frozen=True)
class UpdateUserEmailInputDTO:
    """Input for UpdateUserEmailUseCase."""

    user_id: uuid.UUID
    new_email: str


# ── Output DTOs ─────────────────────────────────────────────────────────────


@dataclasses.dataclass(frozen=True)
class UserOutputDTO:
    """Returned by use cases that expose a single User."""

    id: uuid.UUID
    username: str
    email: str
    is_active: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
