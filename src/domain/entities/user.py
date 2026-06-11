"""User entity.

The central user entity. Enforces its own invariants inside __init__.
No ORM decorators, no HTTP types, no framework code — pure Python.
"""

from __future__ import annotations

import datetime

from src.domain.exceptions import InvalidValueError
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId

_MIN_USERNAME_LEN = 3
_MAX_USERNAME_LEN = 50


class User:
    """User entity — represents a registered application user.

    Invariants enforced at construction time:
      - username must be between 3–50 characters
      - email must be valid (delegated to Email value object)
      - password_hash must not be empty
    """

    def __init__(
        self,
        *,
        id: UserId,
        username: str,
        email: Email,
        password_hash: str,
        is_active: bool = True,
        created_at: datetime.datetime | None = None,
        updated_at: datetime.datetime | None = None,
    ) -> None:
        self._validate_username(username)
        if not password_hash.strip():
            raise InvalidValueError("password_hash must not be empty.")

        self._id = id
        self._username = username
        self._email = email
        self._password_hash = password_hash
        self._is_active = is_active
        self._created_at = created_at or datetime.datetime.now(datetime.UTC)
        self._updated_at = updated_at or self._created_at

    # ── Invariant helpers ───────────────────────────────────────────────────

    @staticmethod
    def _validate_username(username: str) -> None:
        length = len(username.strip())
        if not (_MIN_USERNAME_LEN <= length <= _MAX_USERNAME_LEN):
            raise InvalidValueError(
                f"Username must be between {_MIN_USERNAME_LEN} and "
                f"{_MAX_USERNAME_LEN} characters; got {length}."
            )

    # ── Read-only properties ────────────────────────────────────────────────

    @property
    def id(self) -> UserId:
        return self._id

    @property
    def username(self) -> str:
        return self._username

    @property
    def email(self) -> Email:
        return self._email

    @property
    def password_hash(self) -> str:
        return self._password_hash

    @property
    def is_active(self) -> bool:
        return self._is_active

    @property
    def created_at(self) -> datetime.datetime:
        return self._created_at

    @property
    def updated_at(self) -> datetime.datetime:
        return self._updated_at

    # ── Mutating domain behaviours ──────────────────────────────────────────

    def change_email(self, new_email: Email) -> None:
        """Update the user's e-mail address and touch updated_at."""
        self._email = new_email
        self._touch()

    def deactivate(self) -> None:
        """Soft-delete the user."""
        self._is_active = False
        self._touch()

    def activate(self) -> None:
        """Re-activate a previously deactivated user."""
        self._is_active = True
        self._touch()

    def update_password_hash(self, new_hash: str) -> None:
        if not new_hash.strip():
            raise InvalidValueError("New password hash must not be empty.")
        self._password_hash = new_hash
        self._touch()

    # ── Private helpers ─────────────────────────────────────────────────────

    def _touch(self) -> None:
        self._updated_at = datetime.datetime.now(datetime.UTC)

    # ── Dunder ──────────────────────────────────────────────────────────────

    def __repr__(self) -> str:
        return f"User(id={self._id}, username={self._username!r}, email={self._email})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, User):
            return self._id == other._id
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._id)
