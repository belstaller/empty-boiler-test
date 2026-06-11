"""Unit tests for the Email value object."""

from __future__ import annotations

import pytest

from src.domain.exceptions import InvalidValueError
from src.domain.value_objects.email import Email


class TestEmailValueObject:
    def test_valid_email_is_accepted(self) -> None:
        email = Email("Alice@Example.COM")
        assert str(email) == "alice@example.com"

    def test_email_is_normalised_to_lowercase(self) -> None:
        email = Email("USER@DOMAIN.ORG")
        assert email.value == "user@domain.org"

    def test_invalid_email_raises_domain_error(self) -> None:
        with pytest.raises(InvalidValueError):
            Email("not-an-email")

    def test_equality_by_value(self) -> None:
        assert Email("a@b.com") == Email("A@B.COM")

    def test_inequality_with_different_address(self) -> None:
        assert Email("a@b.com") != Email("x@y.com")

    def test_hashable(self) -> None:
        s = {Email("a@b.com"), Email("A@B.COM")}
        assert len(s) == 1

    def test_repr(self) -> None:
        assert "alice@example.com" in repr(Email("alice@example.com"))
