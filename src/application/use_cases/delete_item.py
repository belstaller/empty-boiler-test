"""DeleteItemUseCase."""

from __future__ import annotations

from src.application.dtos.item_dtos import DeleteItemInputDTO
from src.domain.exceptions import AuthorizationError, EntityNotFoundError
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId


class DeleteItemUseCase:
    """Delete an item — only the owner may do so."""

    def __init__(self, item_repository: AbstractItemRepository) -> None:
        self._item_repo = item_repository

    async def execute(self, dto: DeleteItemInputDTO) -> None:
        item_id = ItemId(dto.item_id)
        item = await self._item_repo.get_by_id(item_id)

        if item is None:
            raise EntityNotFoundError(f"Item '{dto.item_id}' not found.")

        if item.owner_id != UserId(dto.requester_id):
            raise AuthorizationError("You are not allowed to delete this item.")

        await self._item_repo.delete(item_id)
