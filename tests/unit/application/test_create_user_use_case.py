"""Unit tests for CreateUserUseCase.

Dependencies (repository, password service) are replaced with
in-memory fakes — no DB or external calls.
"""

from __future__ import annotations

from typing import Sequence

import pytest

from src.application.dtos.user_dtos import CreateUserInputDTO
from src.application.use_cases.create_user import CreateUserUseCase
from src.domain.entities.user import User
from src.domain.exceptions import DuplicateEntityError, InvalidValueError
from src.domain.repositories.user_repository import AbstractUserRepository
from src.domain.services.password_service import AbstractPasswordService
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId


# ── Fakes ────────────────────────────────────────────────────────────────────


class InMemoryUserRepository(AbstractUserRepository):
    """Minimal in-memory repository for testing."""

    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    async def get_by_id(self, user_id: UserId) -> User | None:
        return self._users.get(str(user_id))

    async def get_by_email(self, email: Email) -> User | None:
        return next((u for u in self._users.values() if u.email == email), None)

    async def get_by_username(self, username: str) -> User | None:
        return next((u for u in self._users.values() if u.username == username), None)

    async def list_all(self, *, limit: int = 100, offset: int = 0) -> Sequence[User]:
        return list(self._users.values())[offset : offset + limit]

    async def save(self, user: User) -> None:
        self._users[str(user.id)] = user

    async def delete(self, user_id: UserId) -> None:
        self._users.pop(str(user_id), None)

    async def exists_by_email(self, email: Email) -> bool:
        return any(u.email == email for u in self._users.values())

    async def exists_by_username(self, username: str) -> bool:
        return any(u.username == username for u in self._users.values())


class FakePasswordService(AbstractPasswordService):
    def hash(self, plain_password: str) -> str:
        return f"hashed:{plain_password}"

    def verify(self, plain_password: str, hashed_password: str) -> bool:
        return hashed_password == f"hashed:{plain_password}"


# ── Tests ────────────────────────────────────────────────────────────────────


@pytest.fixture
def use_case() -> CreateUserUseCase:
    return CreateUserUseCase(
        user_repository=InMemoryUserRepository(),
        password_service=FakePasswordService(),
    )


@pytest.mark.asyncio
async def test_creates_user_and_returns_dto(use_case: CreateUserUseCase) -> None:
    dto = CreateUserInputDTO(
        username="alice",
        email="alice@example.com",
        password="password123",
    )
    result = await use_case.execute(dto)

    assert result.username == "alice"
    assert result.email == "alice@example.com"
    assert result.is_active is True
    assert result.id is not None


@pytest.mark.asyncio
async def test_duplicate_email_raises(use_case: CreateUserUseCase) -> None:
    dto = CreateUserInputDTO(
        username="alice",
        email="alice@example.com",
        password="password123",
    )
    await use_case.execute(dto)

    with pytest.raises(DuplicateEntityError):
        await use_case.execute(
            CreateUserInputDTO(username="alice2", email="alice@example.com", password="pw")
        )


@pytest.mark.asyncio
async def test_duplicate_username_raises(use_case: CreateUserUseCase) -> None:
    await use_case.execute(
        CreateUserInputDTO(username="alice", email="a@example.com", password="pw")
    )
    with pytest.raises(DuplicateEntityError):
        await use_case.execute(
            CreateUserInputDTO(username="alice", email="b@example.com", password="pw")
        )


@pytest.mark.asyncio
async def test_invalid_email_raises(use_case: CreateUserUseCase) -> None:
    with pytest.raises(InvalidValueError):
        await use_case.execute(
            CreateUserInputDTO(username="alice", email="not-valid", password="pw")
        )
