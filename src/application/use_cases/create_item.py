"""CreateItemUseCase."""

from __future__ import annotations

from src.application.dtos.item_dtos import CreateItemInputDTO, ItemOutputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.entities.item import Item
from src.domain.exceptions import EntityNotFoundError
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.repositories.user_repository import AbstractUserRepository
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId


class CreateItemUseCase:
    """Create a new item owned by a registered user."""

    def __init__(
        self,
        item_repository: AbstractItemRepository,
        user_repository: AbstractUserRepository,
    ) -> None:
        self._item_repo = item_repository
        self._user_repo = user_repository

    async def execute(self, dto: CreateItemInputDTO) -> ItemOutputDTO:
        owner_id = UserId(dto.owner_id)
        owner = await self._user_repo.get_by_id(owner_id)
        if owner is None:
            raise EntityNotFoundError(f"User '{dto.owner_id}' not found.")

        item = Item(
            id=ItemId.generate(),
            owner_id=owner_id,
            title=dto.title,
            description=dto.description,
        )

        await self._item_repo.save(item)
        return ItemMapper.to_output_dto(item)
