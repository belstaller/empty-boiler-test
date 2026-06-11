"""UserRepository interface.

Defines the persistence contract for User aggregates.
Infrastructure layer provides the concrete implementation.
Domain layer only knows this abstract interface.
"""

from __future__ import annotations

import abc
from typing import Sequence

from src.domain.entities.user import User
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId


class AbstractUserRepository(abc.ABC):
    """Abstract repository for User persistence operations.

    All methods are async — the application is built on async I/O.
    Concrete implementations live in src/infrastructure/repositories/.
    """

    @abc.abstractmethod
    async def get_by_id(self, user_id: UserId) -> User | None:
        """Retrieve a single user by their ID. Returns None if not found."""

    @abc.abstractmethod
    async def get_by_email(self, email: Email) -> User | None:
        """Retrieve a user by e-mail. Returns None if not found."""

    @abc.abstractmethod
    async def get_by_username(self, username: str) -> User | None:
        """Retrieve a user by username. Returns None if not found."""

    @abc.abstractmethod
    async def list_all(self, *, limit: int = 100, offset: int = 0) -> Sequence[User]:
        """Return a paginated list of all users."""

    @abc.abstractmethod
    async def save(self, user: User) -> None:
        """Persist a new or updated User aggregate (upsert semantics)."""

    @abc.abstractmethod
    async def delete(self, user_id: UserId) -> None:
        """Permanently remove a user by ID."""

    @abc.abstractmethod
    async def exists_by_email(self, email: Email) -> bool:
        """Return True if a user with this e-mail already exists."""

    @abc.abstractmethod
    async def exists_by_username(self, username: str) -> bool:
        """Return True if a user with this username already exists."""
