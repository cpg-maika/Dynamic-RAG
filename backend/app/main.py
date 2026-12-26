r"""Entry point. Run from backend/ with: .venv\Scripts\uvicorn app.main:app --reload"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import health
from app.core.database import get_engine

API_PREFIX = "/api"


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield
    await get_engine().dispose()


def create_app() -> FastAPI:
    app = FastAPI(title="Dynamic RAG", lifespan=lifespan)
    app.include_router(health.router, prefix=API_PREFIX)
    return app


app = create_app()
