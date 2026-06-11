"""Unit tests for the Item entity."""

from __future__ import annotations

import pytest

from src.domain.entities.item import Item
from src.domain.exceptions import InvalidValueError
from src.domain.value_objects.item_id import ItemId
from src.domain.value_objects.user_id import UserId


def make_item(**overrides: object) -> Item:
    defaults = dict(
        id=ItemId.generate(),
        owner_id=UserId.generate(),
        title="My Item",
        description="A description",
    )
    defaults.update(overrides)
    return Item(**defaults)  # type: ignore[arg-type]


class TestItemEntity:
    def test_creates_valid_item(self) -> None:
        item = make_item()
        assert item.title == "My Item"
        assert item.is_published is False

    def test_empty_title_raises(self) -> None:
        with pytest.raises(InvalidValueError):
            make_item(title="   ")

    def test_title_too_long_raises(self) -> None:
        with pytest.raises(InvalidValueError):
            make_item(title="x" * 201)

    def test_publish_sets_flag(self) -> None:
        item = make_item()
        item.publish()
        assert item.is_published is True

    def test_unpublish_clears_flag(self) -> None:
        item = make_item()
        item.publish()
        item.unpublish()
        assert item.is_published is False

    def test_update_title(self) -> None:
        item = make_item()
        item.update(title="New Title")
        assert item.title == "New Title"
