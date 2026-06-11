"""CreateUserUseCase.

Orchestrates domain objects to register a new user.
Never touches any ORM, DB driver, or HTTP type.
"""

from __future__ import annotations

from src.application.dtos.user_dtos import CreateUserInputDTO, UserOutputDTO
from src.application.mappers.user_mapper import UserMapper
from src.domain.entities.user import User
from src.domain.exceptions import DuplicateEntityError
from src.domain.repositories.user_repository import AbstractUserRepository
from src.domain.services.password_service import AbstractPasswordService
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId


class CreateUserUseCase:
    """Register a new user.

    Checks for uniqueness, hashes the password, constructs the User
    aggregate, persists it, and returns an output DTO.
    """

    def __init__(
        self,
        user_repository: AbstractUserRepository,
        password_service: AbstractPasswordService,
    ) -> None:
        self._user_repo = user_repository
        self._password_svc = password_service

    async def execute(self, dto: CreateUserInputDTO) -> UserOutputDTO:
        email = Email(dto.email)  # raises InvalidValueError if bad

        if await self._user_repo.exists_by_email(email):
            raise DuplicateEntityError(
                f"A user with email '{email}' already exists."
            )
        if await self._user_repo.exists_by_username(dto.username):
            raise DuplicateEntityError(
                f"A user with username '{dto.username}' already exists."
            )

        password_hash = self._password_svc.hash(dto.password)

        user = User(
            id=UserId.generate(),
            username=dto.username,
            email=email,
            password_hash=password_hash,
        )

        await self._user_repo.save(user)
        return UserMapper.to_output_dto(user)
