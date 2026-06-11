"""ListUsersUseCase.

Returns a paginated list of all users.
"""

from __future__ import annotations

import dataclasses

from src.application.dtos.user_dtos import UserOutputDTO
from src.application.mappers.user_mapper import UserMapper
from src.domain.repositories.user_repository import AbstractUserRepository


@dataclasses.dataclass(frozen=True)
class ListUsersInputDTO:
    limit: int = 100
    offset: int = 0


class ListUsersUseCase:
    """Return a paginated list of all users."""

    def __init__(self, user_repository: AbstractUserRepository) -> None:
        self._user_repo = user_repository

    async def execute(self, dto: ListUsersInputDTO) -> list[UserOutputDTO]:
        users = await self._user_repo.list_all(limit=dto.limit, offset=dto.offset)
        return [UserMapper.to_output_dto(u) for u in users]
