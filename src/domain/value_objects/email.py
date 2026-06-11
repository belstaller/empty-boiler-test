"""Email value object.

An immutable, validated representation of an e-mail address.
Equality is determined purely by value.

No external imports — only Python stdlib.
"""

from __future__ import annotations

import re

from src.domain.exceptions import InvalidValueError

# RFC 5322-simplified pattern — sufficient for domain validation
_EMAIL_RE = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")


class Email:
    """Immutable value object representing a validated e-mail address."""

    __slots__ = ("_value",)

    def __init__(self, value: str) -> None:
        normalized = value.strip().lower()
        if not _EMAIL_RE.match(normalized):
            raise InvalidValueError(f"'{value}' is not a valid e-mail address.")
        self._value = normalized

    @property
    def value(self) -> str:
        return self._value

    # ── Equality & hashing ──────────────────────────────────────────────────

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Email):
            return self._value == other._value
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return f"Email({self._value!r})"

    def __str__(self) -> str:
        return self._value
