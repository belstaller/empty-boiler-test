"""SQLAlchemy implementation of AbstractUserRepository.

Maps between UserModel (ORM) and User (domain entity).
All business rules stay in the domain — this file only handles DB I/O.
"""

from __future__ import annotations

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.user import User
from src.domain.repositories.user_repository import AbstractUserRepository
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId
from src.infrastructure.database.models.user_model import UserModel


class SQLUserRepository(AbstractUserRepository):
    """Concrete user repository backed by PostgreSQL via SQLAlchemy."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    # ── Mapping helpers ─────────────────────────────────────────────────────

    @staticmethod
    def _to_domain(model: UserModel) -> User:
        """Convert an ORM model row into a domain User entity."""
        return User(
            id=UserId(model.id),
            username=model.username,
            email=Email(model.email),
            password_hash=model.password_hash,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def _to_model(user: User) -> UserModel:
        """Convert a domain User entity into an ORM model."""
        return UserModel(
            id=user.id.value,
            username=user.username,
            email=str(user.email),
            password_hash=user.password_hash,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    # ── AbstractUserRepository implementation ────────────────────────────────

    async def get_by_id(self, user_id: UserId) -> User | None:
        result = await self._session.get(UserModel, user_id.value)
        return self._to_domain(result) if result else None

    async def get_by_email(self, email: Email) -> User | None:
        stmt = select(UserModel).where(UserModel.email == str(email))
        result = await self._session.scalar(stmt)
        return self._to_domain(result) if result else None

    async def get_by_username(self, username: str) -> User | None:
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self._session.scalar(stmt)
        return self._to_domain(result) if result else None

    async def list_all(self, *, limit: int = 100, offset: int = 0) -> Sequence[User]:
        stmt = select(UserModel).order_by(UserModel.created_at.desc()).limit(limit).offset(offset)
        results = await self._session.scalars(stmt)
        return [self._to_domain(row) for row in results]

    async def save(self, user: User) -> None:
        existing = await self._session.get(UserModel, user.id.value)
        if existing:
            # Update fields in-place so SQLAlchemy tracks the change
            existing.username = user.username
            existing.email = str(user.email)
            existing.password_hash = user.password_hash
            existing.is_active = user.is_active
            existing.updated_at = user.updated_at
        else:
            self._session.add(self._to_model(user))

    async def delete(self, user_id: UserId) -> None:
        model = await self._session.get(UserModel, user_id.value)
        if model:
            await self._session.delete(model)

    async def exists_by_email(self, email: Email) -> bool:
        stmt = select(UserModel.id).where(UserModel.email == str(email))
        result = await self._session.scalar(stmt)
        return result is not None

    async def exists_by_username(self, username: str) -> bool:
        stmt = select(UserModel.id).where(UserModel.username == username)
        result = await self._session.scalar(stmt)
        return result is not None
