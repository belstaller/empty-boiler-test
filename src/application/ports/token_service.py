"""TokenService port.

The application layer needs to issue and verify auth tokens, but it must
not know whether those tokens are JWTs, opaque strings, etc.
This port is implemented in infrastructure.
"""

from __future__ import annotations

import abc
import uuid


@dataclasses.dataclass(frozen=True)
class TokenPayload:
    user_id: uuid.UUID


import dataclasses


class AbstractTokenService(abc.ABC):
    """Abstract service for creating and validating access tokens."""

    @abc.abstractmethod
    def create_access_token(self, user_id: uuid.UUID) -> str:
        """Return a signed access token string for the given user ID."""

    @abc.abstractmethod
    def decode_access_token(self, token: str) -> TokenPayload:
        """Decode and validate a token. Raises ValueError if invalid."""
