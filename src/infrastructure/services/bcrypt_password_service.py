"""BcryptPasswordService — concrete implementation of AbstractPasswordService.

Uses passlib[bcrypt] for secure password hashing.
Infrastructure errors are caught and re-raised as domain exceptions.
"""

from __future__ import annotations

from passlib.context import CryptContext

from src.domain.exceptions import DomainException
from src.domain.services.password_service import AbstractPasswordService

_pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class BcryptPasswordService(AbstractPasswordService):
    """Bcrypt-based password hashing via passlib."""

    def hash(self, plain_password: str) -> str:
        try:
            return _pwd_context.hash(plain_password)
        except Exception as exc:
            raise DomainException("Failed to hash password.") from exc

    def verify(self, plain_password: str, hashed_password: str) -> bool:
        try:
            return _pwd_context.verify(plain_password, hashed_password)
        except Exception:
            return False
