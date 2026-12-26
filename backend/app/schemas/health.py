"""Response shape of the health endpoint."""

from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    database_connected: bool
    pgvector_version: str | None
    """None when the extension is not enabled in this database."""
    detail: str | None = None
    """What to do next when status is "degraded"."""
