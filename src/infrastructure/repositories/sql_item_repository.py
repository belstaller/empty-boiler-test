"""SQLAlchemy implementation of AbstractItemRepository."""

from __future__ import annotations

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.item import Item
from src.domain.repositories.item_repository import AbstractItemRepository
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId
from src.infrastructure.database.models.item_model import ItemModel


class SQLItemRepository(AbstractItemRepository):
    """Concrete item repository backed by PostgreSQL via SQLAlchemy."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    @staticmethod
    def _to_domain(model: ItemModel) -> Item:
        return Item(
            id=ItemId(model.id),
            owner_id=UserId(model.owner_id),
            title=model.title,
            description=model.description,
            is_published=model.is_published,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def _to_model(item: Item) -> ItemModel:
        return ItemModel(
            id=item.id.value,
            owner_id=item.owner_id.value,
            title=item.title,
            description=item.description,
            is_published=item.is_published,
            created_at=item.created_at,
            updated_at=item.updated_at,
        )

    async def get_by_id(self, item_id: ItemId) -> Item | None:
        result = await self._session.get(ItemModel, item_id.value)
        return self._to_domain(result) if result else None

    async def list_by_owner(
        self,
        owner_id: UserId,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> Sequence[Item]:
        stmt = (
            select(ItemModel)
            .where(ItemModel.owner_id == owner_id.value)
            .order_by(ItemModel.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        results = await self._session.scalars(stmt)
        return [self._to_domain(row) for row in results]

    async def save(self, item: Item) -> None:
        existing = await self._session.get(ItemModel, item.id.value)
        if existing:
            existing.title = item.title
            existing.description = item.description
            existing.is_published = item.is_published
            existing.updated_at = item.updated_at
        else:
            self._session.add(self._to_model(item))

    async def delete(self, item_id: ItemId) -> None:
        model = await self._session.get(ItemModel, item_id.value)
        if model:
            await self._session.delete(model)
