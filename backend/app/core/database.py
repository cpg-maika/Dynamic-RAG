"""The database engine: one connection pool shared by the whole process."""

from functools import lru_cache

from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from app.core.config import get_settings

CONNECT_TIMEOUT_SECONDS = 5


@lru_cache
def get_engine() -> AsyncEngine:
    """Create the engine on first use. This does not connect, so the API can start without a DB."""
    return create_async_engine(
        get_settings().database_url,
        pool_pre_ping=True,  # replace connections that died while idle
        connect_args={"timeout": CONNECT_TIMEOUT_SECONDS},
    )
