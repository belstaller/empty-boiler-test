"""UserId value object.

A typed wrapper around a UUID that uniquely identifies a User entity.
Using a dedicated value object (instead of a raw UUID) makes the intent
explicit in method signatures and prevents accidental ID mix-ups.
"""

from __future__ import annotations

import uuid

from src.domain.exceptions import InvalidValueError


class UserId:
    """Immutable value object representing a User's unique identifier."""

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
    def generate(cls) -> "UserId":
        """Factory method — creates a new random UserId."""
        return cls(uuid.uuid4())

    @property
    def value(self) -> uuid.UUID:
        return self._value

    # ── Equality & hashing ──────────────────────────────────────────────────

    def __eq__(self, other: object) -> bool:
        if isinstance(other, UserId):
            return self._value == other._value
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return f"UserId({self._value!r})"

    def __str__(self) -> str:
        return str(self._value)
