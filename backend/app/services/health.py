"""Checks whether the parts the app depends on are ready."""

import logging

import asyncpg
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncEngine

from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)

PGVECTOR_VERSION_SQL = text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")

# asyncpg can raise its own errors, or OSError (refused, timed out), before SQLAlchemy wraps them.
CONNECTION_ERRORS = (SQLAlchemyError, asyncpg.PostgresError, asyncpg.InterfaceError, OSError)


async def check_health(engine: AsyncEngine) -> HealthResponse:
    try:
        async with engine.connect() as connection:
            pgvector_version = await connection.scalar(PGVECTOR_VERSION_SQL)
    except CONNECTION_ERRORS as error:
        # The real reason goes to the log only: it can contain host and user names.
        logger.warning("Database health check failed: %s", error)
        return HealthResponse(
            status="degraded",
            database_connected=False,
            pgvector_version=None,
            detail="Cannot connect to PostgreSQL. Check that it is running and that .env is right.",
        )

    if pgvector_version is None:
        return HealthResponse(
            status="degraded",
            database_connected=True,
            pgvector_version=None,
            detail=r"pgvector is not enabled. In backend, run: .venv\Scripts\alembic upgrade head",
        )

    return HealthResponse(status="ok", database_connected=True, pgvector_version=pgvector_version)
