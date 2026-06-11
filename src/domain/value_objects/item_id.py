"""ItemId value object.

A typed UUID wrapper that uniquely identifies an Item entity.
"""

from __future__ import annotations

import uuid

from src.domain.exceptions import InvalidValueError


class ItemId:
    """Immutable value object representing an Item's unique identifier."""

    __slots__ = ("_value",)

    def __init__(self, value: str | uuid.UUID) -> None:
        if isinstance(value, uuid.UUID):
            self._value = value
        else:
            try:
                self._value = uuid.UUID(str(value))
            except ValueError as exc:
                raise InvalidValueError(f"'{value}' is not a valid UUID.") from exc

    @classmethod
    def generate(cls) -> "ItemId":
        return cls(uuid.uuid4())

    @property
    def value(self) -> uuid.UUID:
        return self._value

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ItemId):
            return self._value == other._value
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return f"ItemId({self._value!r})"

    def __str__(self) -> str:
        return str(self._value)
