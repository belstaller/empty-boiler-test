"""UserMapper — converts User entities to UserOutputDTOs.

Mappers keep the conversion logic out of both use cases and entities,
following the Single Responsibility Principle.
"""

from __future__ import annotations

from src.application.dtos.user_dtos import UserOutputDTO
from src.domain.entities.user import User


class UserMapper:
    """Stateless mapper for User ↔ DTO conversions."""

    @staticmethod
    def to_output_dto(user: User) -> UserOutputDTO:
        return UserOutputDTO(
            id=user.id.value,
            username=user.username,
            email=str(user.email),
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
