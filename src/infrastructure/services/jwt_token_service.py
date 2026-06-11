"""JWTTokenService — concrete implementation of AbstractTokenService.

Issues and verifies JSON Web Tokens using python-jose.
"""

from __future__ import annotations

import datetime
import uuid

from jose import JWTError, jwt

from src.application.ports.token_service import AbstractTokenService, TokenPayload
from src.infrastructure.config.settings import settings


class JWTTokenService(AbstractTokenService):
    """Stateless JWT token service."""

    def create_access_token(self, user_id: uuid.UUID) -> str:
        expire = datetime.datetime.now(datetime.UTC) + datetime.timedelta(
            minutes=settings.access_token_expire_minutes
        )
        payload = {
            "sub": str(user_id),
            "exp": expire,
            "iat": datetime.datetime.now(datetime.UTC),
        }
        return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)

    def decode_access_token(self, token: str) -> TokenPayload:
        try:
            data = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
            sub: str | None = data.get("sub")
            if sub is None:
                raise ValueError("Token missing 'sub' claim.")
            return TokenPayload(user_id=uuid.UUID(sub))
        except (JWTError, ValueError) as exc:
            raise ValueError(f"Invalid token: {exc}") from exc
