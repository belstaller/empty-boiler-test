"""GetUserUseCase.

Fetches a single user by their UUID and returns an output DTO.
"""

from __future__ import annotations

from src.application.dtos.user_dtos import GetUserInputDTO, UserOutputDTO
from src.application.mappers.user_mapper import UserMapper
from src.domain.exceptions import EntityNotFoundError
from src.domain.repositories.user_repository import AbstractUserRepository
from src.domain.value_objects.user_id import UserId


class GetUserUseCase:
    """Retrieve a user by ID."""

    def __init__(self, user_repository: AbstractUserRepository) -> None:
        self._user_repo = user_repository

    async def execute(self, dto: GetUserInputDTO) -> UserOutputDTO:
        user = await self._user_repo.get_by_id(UserId(dto.user_id))
        if user is None:
            raise EntityNotFoundError(f"User '{dto.user_id}' not found.")
        return UserMapper.to_output_dto(user)
