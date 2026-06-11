"""Unit tests for DeleteItemUseCase — verifies authorization enforcement."""

from __future__ import annotations

from typing import Sequence

import pytest

from src.application.dtos.item_dtos import DeleteItemInputDTO
from src.application.use_cases.delete_item import DeleteItemUseCase
from src.domain.entities.item import Item
from src.domain.exceptions import AuthorizationError, EntityNotFoundError
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId


class InMemoryItemRepository(AbstractItemRepository):
    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    async def get_by_id(self, item_id: ItemId) -> Item | None:
        return self._items.get(str(item_id))

    async def list_by_owner(
        self, owner_id: UserId, *, limit: int = 100, offset: int = 0
    ) -> Sequence[Item]:
        return [i for i in self._items.values() if i.owner_id == owner_id]

    async def save(self, item: Item) -> None:
        self._items[str(item.id)] = item

    async def delete(self, item_id: ItemId) -> None:
        self._items.pop(str(item_id), None)


@pytest.fixture
def owner_id() -> UserId:
    return UserId.generate()


@pytest.fixture
def item(owner_id: UserId) -> Item:
    return Item(id=ItemId.generate(), owner_id=owner_id, title="Test Item")


@pytest.fixture
def repo(item: Item) -> InMemoryItemRepository:
    r = InMemoryItemRepository()
    r._items[str(item.id)] = item
    return r


@pytest.mark.asyncio
async def test_owner_can_delete_item(
    owner_id: UserId, item: Item, repo: InMemoryItemRepository
) -> None:
    use_case = DeleteItemUseCase(item_repository=repo)
    await use_case.execute(
        DeleteItemInputDTO(item_id=item.id.value, requester_id=owner_id.value)
    )
    assert await repo.get_by_id(item.id) is None


@pytest.mark.asyncio
async def test_non_owner_cannot_delete_item(
    item: Item, repo: InMemoryItemRepository
) -> None:
    use_case = DeleteItemUseCase(item_repository=repo)
    stranger_id = UserId.generate()
    with pytest.raises(AuthorizationError):
        await use_case.execute(
            DeleteItemInputDTO(item_id=item.id.value, requester_id=stranger_id.value)
        )


@pytest.mark.asyncio
async def test_delete_nonexistent_item_raises(repo: InMemoryItemRepository) -> None:
    use_case = DeleteItemUseCase(item_repository=repo)
    with pytest.raises(EntityNotFoundError):
        await use_case.execute(
            DeleteItemInputDTO(
                item_id=ItemId.generate().value,
                requester_id=UserId.generate().value,
            )
        )
