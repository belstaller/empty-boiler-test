"""ItemRepository interface.

Defines the persistence contract for Item aggregates.
"""

from __future__ import annotations

import abc
from typing import Sequence

from src.domain.entities.item import Item
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId


class AbstractItemRepository(abc.ABC):
    """Abstract repository for Item persistence operations."""

    @abc.abstractmethod
    async def get_by_id(self, item_id: ItemId) -> Item | None:
        """Retrieve a single item by its ID."""

    @abc.abstractmethod
    async def list_by_owner(
        self,
        owner_id: UserId,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> Sequence[Item]:
        """Return a paginated list of items owned by a specific user."""

    @abc.abstractmethod
    async def save(self, item: Item) -> None:
        """Persist a new or updated Item aggregate."""

    @abc.abstractmethod
    async def delete(self, item_id: ItemId) -> None:
        """Permanently remove an item by ID."""
