"""ListItemsByOwnerUseCase."""

from __future__ import annotations

from src.application.dtos.item_dtos import ItemOutputDTO, ListItemsByOwnerInputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.value_objects.user_id import UserId


class ListItemsByOwnerUseCase:
    """Return all items owned by a specific user, paginated."""

    def __init__(self, item_repository: AbstractItemRepository) -> None:
        self._item_repo = item_repository

    async def execute(self, dto: ListItemsByOwnerInputDTO) -> list[ItemOutputDTO]:
        items = await self._item_repo.list_by_owner(
            UserId(dto.owner_id),
            limit=dto.limit,
            offset=dto.offset,
        )
        return [ItemMapper.to_output_dto(i) for i in items]
