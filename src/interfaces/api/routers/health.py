"""Health-check router.

A simple liveness/readiness endpoint.  No use case needed here —
the health check is an operational concern, not a business one.
"""

from __future__ import annotations

from fastapi import APIRouter

from src.interfaces.api.schemas.common_schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse, summary="Health check")
async def health_check() -> HealthResponse:
    """Returns service liveness status."""
    return HealthResponse(status="ok", version="0.1.0")
