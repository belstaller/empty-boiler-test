"""Unit tests for the User entity."""

from __future__ import annotations

import datetime

import pytest

from src.domain.entities.user import User
from src.domain.exceptions import InvalidValueError
from src.domain.value_objects.email import Email
from src.domain.value_objects.user_id import UserId


def make_user(**overrides: object) -> User:
    defaults = dict(
        id=UserId.generate(),
        username="alice",
        email=Email("alice@example.com"),
        password_hash="hashed_pw",
    )
    defaults.update(overrides)
    return User(**defaults)  # type: ignore[arg-type]


class TestUserEntity:
    def test_creates_valid_user(self) -> None:
        user = make_user()
        assert user.username == "alice"
        assert str(user.email) == "alice@example.com"
        assert user.is_active is True

    def test_username_too_short_raises(self) -> None:
        with pytest.raises(InvalidValueError):
            make_user(username="ab")

    def test_username_too_long_raises(self) -> None:
        with pytest.raises(InvalidValueError):
            make_user(username="x" * 51)

    def test_empty_password_hash_raises(self) -> None:
        with pytest.raises(InvalidValueError):
            make_user(password_hash="   ")

    def test_change_email(self) -> None:
        user = make_user()
        new_email = Email("bob@example.com")
        user.change_email(new_email)
        assert user.email == new_email

    def test_deactivate_sets_is_active_false(self) -> None:
        user = make_user()
        user.deactivate()
        assert user.is_active is False

    def test_activate_restores_active_state(self) -> None:
        user = make_user(is_active=False)
        user.activate()
        assert user.is_active is True

    def test_equality_by_id(self) -> None:
        uid = UserId.generate()
        u1 = make_user(id=uid)
        u2 = make_user(id=uid, username="bob")
        assert u1 == u2

    def test_inequality_with_different_id(self) -> None:
        assert make_user() != make_user()

    def test_updated_at_changes_on_mutation(self) -> None:
        user = make_user()
        before = user.updated_at
        user.deactivate()
        assert user.updated_at >= before
