"""FastAPI application entry point.

This is the top-level file that wires everything together:
  - Creates the FastAPI app instance
  - Registers routers
  - Registers exception handlers
  - Manages application lifespan (DB connection pool)

Run with:
    uvicorn src.interfaces.main:app --reload
"""

from __future__ import annotations

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.infrastructure.config.settings import settings
from src.infrastructure.database.session import engine
from src.interfaces.api.exception_handlers import register_exception_handlers
from src.interfaces.api.routers import health, items, users


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Manage the application lifecycle.

    Startup: verify DB connectivity.
    Shutdown: dispose the connection pool cleanly.
    """
    # ── Startup ──────────────────────────────────────────────────────────────
    async with engine.begin() as conn:
        # Lightweight connectivity check — raises immediately if DB is down
        await conn.run_sync(lambda _: None)

    yield  # Application runs here

    # ── Shutdown ─────────────────────────────────────────────────────────────
    await engine.dispose()


def create_app() -> FastAPI:
    """Application factory — builds and returns the configured FastAPI app."""
    app = FastAPI(
        title=settings.app_name,
        description="Production-ready API built with FastAPI + Clean Architecture",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    # ── CORS ─────────────────────────────────────────────────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ── Exception handlers ───────────────────────────────────────────────────
    register_exception_handlers(app)

    # ── Routers ──────────────────────────────────────────────────────────────
    app.include_router(health.router)
    app.include_router(users.router, prefix="/api/v1")
    app.include_router(items.router, prefix="/api/v1")

    return app


# Module-level app instance — used by uvicorn and pytest
app = create_app()
