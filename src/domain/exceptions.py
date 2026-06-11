"""Domain-level exceptions.

All exceptions raised from within the domain layer.
They carry semantic meaning about what went wrong in business terms.
No framework dependencies allowed here.
"""


class DomainException(Exception):
    """Base class for all domain exceptions."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class EntityNotFoundError(DomainException):
    """Raised when a requested entity does not exist."""


class DuplicateEntityError(DomainException):
    """Raised when attempting to create an entity that already exists."""


class InvalidValueError(DomainException):
    """Raised when a value object receives an invalid value."""


class AuthorizationError(DomainException):
    """Raised when a user attempts an action they are not permitted to do."""
