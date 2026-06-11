"""Global FastAPI exception handlers.

Converts domain and application exceptions into consistent JSON responses.
Keeps error-handling logic in one place instead of scattered across routers.
"""

from __future__ import annotations

from fastapi import Request
from fastapi.responses import JSONResponse

from src.domain.exceptions import (
    AuthorizationError,
    DomainException,
    DuplicateEntityError,
    EntityNotFoundError,
    InvalidValueError,
)


async def domain_exception_handler(request: Request, exc: DomainException) -> JSONResponse:
    """Catch-all for unhandled domain exceptions."""
    return JSONResponse(status_code=500, content={"detail": exc.message})


async def entity_not_found_handler(request: Request, exc: EntityNotFoundError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": exc.message})


async def duplicate_entity_handler(request: Request, exc: DuplicateEntityError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": exc.message})


async def invalid_value_handler(request: Request, exc: InvalidValueError) -> JSONResponse:
    return JSONResponse(status_code=422, content={"detail": exc.message})


async def authorization_error_handler(request: Request, exc: AuthorizationError) -> JSONResponse:
    return JSONResponse(status_code=403, content={"detail": exc.message})


def register_exception_handlers(app: "FastAPI") -> None:  # type: ignore[name-defined]
    """Register all domain exception handlers on the FastAPI app instance."""
    from fastapi import FastAPI  # local import to avoid circular

    app.add_exception_handler(EntityNotFoundError, entity_not_found_handler)  # type: ignore[arg-type]
    app.add_exception_handler(DuplicateEntityError, duplicate_entity_handler)  # type: ignore[arg-type]
    app.add_exception_handler(InvalidValueError, invalid_value_handler)  # type: ignore[arg-type]
    app.add_exception_handler(AuthorizationError, authorization_error_handler)  # type: ignore[arg-type]
    app.add_exception_handler(DomainException, domain_exception_handler)  # type: ignore[arg-type]
