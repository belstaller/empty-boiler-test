"""Item entity.

Represents a generic "item" owned by a User.
Demonstrates a second entity with a foreign-key relationship expressed
purely as a value object (UserId), not an ORM relationship.
"""

from __future__ import annotations

import datetime

from src.domain.exceptions import InvalidValueError
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId

_MAX_TITLE_LEN = 200
_MAX_DESCRIPTION_LEN = 2000


class Item:
    """Item entity — a piece of content owned by a User."""

    def __init__(
        self,
        *,
        id: ItemId,
        owner_id: UserId,
        title: str,
        description: str = "",
        is_published: bool = False,
        created_at: datetime.datetime | None = None,
        updated_at: datetime.datetime | None = None,
    ) -> None:
        self._validate_title(title)
        self._validate_description(description)

        self._id = id
        self._owner_id = owner_id
        self._title = title
        self._description = description
        self._is_published = is_published
        self._created_at = created_at or datetime.datetime.now(datetime.UTC)
        self._updated_at = updated_at or self._created_at

    # ── Invariant helpers ───────────────────────────────────────────────────

    @staticmethod
    def _validate_title(title: str) -> None:
        if not title.strip():
            raise InvalidValueError("Item title must not be empty.")
        if len(title) > _MAX_TITLE_LEN:
            raise InvalidValueError(
                f"Item title must not exceed {_MAX_TITLE_LEN} characters."
            )

    @staticmethod
    def _validate_description(description: str) -> None:
        if len(description) > _MAX_DESCRIPTION_LEN:
            raise InvalidValueError(
                f"Item description must not exceed {_MAX_DESCRIPTION_LEN} characters."
            )

    # ── Read-only properties ────────────────────────────────────────────────

    @property
    def id(self) -> ItemId:
        return self._id

    @property
    def owner_id(self) -> UserId:
        return self._owner_id

    @property
    def title(self) -> str:
        return self._title

    @property
    def description(self) -> str:
        return self._description

    @property
    def is_published(self) -> bool:
        return self._is_published

    @property
    def created_at(self) -> datetime.datetime:
        return self._created_at

    @property
    def updated_at(self) -> datetime.datetime:
        return self._updated_at

    # ── Mutating domain behaviours ──────────────────────────────────────────

    def update(self, *, title: str | None = None, description: str | None = None) -> None:
        if title is not None:
            self._validate_title(title)
            self._title = title
        if description is not None:
            self._validate_description(description)
            self._description = description
        self._touch()

    def publish(self) -> None:
        self._is_published = True
        self._touch()

    def unpublish(self) -> None:
        self._is_published = False
        self._touch()

    # ── Private helpers ─────────────────────────────────────────────────────

    def _touch(self) -> None:
        self._updated_at = datetime.datetime.now(datetime.UTC)

    # ── Dunder ──────────────────────────────────────────────────────────────

    def __repr__(self) -> str:
        return f"Item(id={self._id}, title={self._title!r}, owner_id={self._owner_id})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Item):
            return self._id == other._id
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._id)
