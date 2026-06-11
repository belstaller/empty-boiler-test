"""PasswordService — domain service interface.

Hashing and verification of passwords is a domain concern (we decide
*what* security properties a password must have), but the *mechanism*
(bcrypt, argon2, …) belongs in infrastructure.

This file defines the abstract interface; the concrete implementation
lives in src/infrastructure/.
"""

from __future__ import annotations

import abc


class AbstractPasswordService(abc.ABC):
    """Abstract service for password hashing and verification.

    The domain layer depends on this abstraction.
    Concrete implementations are injected at runtime via DI.
    """

    @abc.abstractmethod
    def hash(self, plain_password: str) -> str:
        """Return a secure hash of the plain-text password."""

    @abc.abstractmethod
    def verify(self, plain_password: str, hashed_password: str) -> bool:
        """Return True if plain_password matches hashed_password."""
