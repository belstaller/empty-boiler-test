"""ItemMapper — converts Item entities to ItemOutputDTOs."""

from __future__ import annotations

from src.application.dtos.item_dtos import ItemOutputDTO
from src.domain.entities.item import Item


class ItemMapper:
    @staticmethod
    def to_output_dto(item: Item) -> ItemOutputDTO:
        return ItemOutputDTO(
            id=item.id.value,
            owner_id=item.owner_id.value,
            title=item.title,
            description=item.description,
            is_published=item.is_published,
            created_at=item.created_at,
            updated_at=item.updated_at,
        )
