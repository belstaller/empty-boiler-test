"""GetItemUseCase."""

from __future__ import annotations

from src.application.dtos.item_dtos import GetItemInputDTO, ItemOutputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.exceptions import EntityNotFoundError
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.value_objects.item_id import ItemId


class GetItemUseCase:
    """Retrieve a single item by ID."""

    def __init__(self, item_repository: AbstractItemRepository) -> None:
        self._item_repo = item_repository

    async def execute(self, dto: GetItemInputDTO) -> ItemOutputDTO:
        item = await self._item_repo.get_by_id(ItemId(dto.item_id))
        if item is None:
            raise EntityNotFoundError(f"Item '{dto.item_id}' not found.")
        return ItemMapper.to_output_dto(item)
