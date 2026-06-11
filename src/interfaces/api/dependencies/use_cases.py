"""Use-case dependency factories.

Each factory function constructs a fully-wired use case by assembling
the appropriate infrastructure implementations.

Controllers depend on these factories via FastAPI's Depends().
This is the ONLY place where infrastructure implementations are
connected to the application layer — dependency inversion in action.
"""

from __future__ import annotations

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.create_user import CreateUserUseCase
from src.application.use_cases.delete_item import DeleteItemUseCase
from src.application.use_cases.get_item import GetItemUseCase
from src.application.use_cases.get_user import GetUserUseCase
from src.application.use_cases.list_items import ListItemsByOwnerUseCase
from src.application.use_cases.list_users import ListUsersUseCase
from src.infrastructure.repositories.sql_item_repository import SQLItemRepository
from src.infrastructure.repositories.sql_user_repository import SQLUserRepository
from src.infrastructure.services.bcrypt_password_service import BcryptPasswordService
from src.infrastructure.services.jwt_token_service import JWTTokenService
from src.interfaces.api.dependencies.database import get_session


# ── Shared service singletons (stateless, safe to reuse) ────────────────────

_password_service = BcryptPasswordService()
_token_service = JWTTokenService()


def get_token_service() -> JWTTokenService:
    return _token_service


# ── User use-case factories ──────────────────────────────────────────────────


def get_create_user_use_case(
    session: AsyncSession = Depends(get_session),
) -> CreateUserUseCase:
    return CreateUserUseCase(
        user_repository=SQLUserRepository(session),
        password_service=_password_service,
    )


def get_user_use_case(
    session: AsyncSession = Depends(get_session),
) -> GetUserUseCase:
    return GetUserUseCase(user_repository=SQLUserRepository(session))


def get_list_users_use_case(
    session: AsyncSession = Depends(get_session),
) -> ListUsersUseCase:
    return ListUsersUseCase(user_repository=SQLUserRepository(session))


# ── Item use-case factories ──────────────────────────────────────────────────


def get_create_item_use_case(
    session: AsyncSession = Depends(get_session),
) -> CreateItemUseCase:
    return CreateItemUseCase(
        item_repository=SQLItemRepository(session),
        user_repository=SQLUserRepository(session),
    )


def get_item_use_case(
    session: AsyncSession = Depends(get_session),
) -> GetItemUseCase:
    return GetItemUseCase(item_repository=SQLItemRepository(session))


def get_list_items_use_case(
    session: AsyncSession = Depends(get_session),
) -> ListItemsByOwnerUseCase:
    return ListItemsByOwnerUseCase(item_repository=SQLItemRepository(session))


def get_delete_item_use_case(
    session: AsyncSession = Depends(get_session),
) -> DeleteItemUseCase:
    return DeleteItemUseCase(item_repository=SQLItemRepository(session))
