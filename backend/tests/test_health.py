"""The health endpoint must answer in every state, above all when the database is down."""

from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.database import get_engine
from app.main import create_app


class FakeConnection:
    def __init__(self, pgvector_version: str | None) -> None:
        self._pgvector_version = pgvector_version

    async def scalar(self, _: object) -> str | None:
        return self._pgvector_version


class FakeEngine:
    def __init__(self, pgvector_version: str | None) -> None:
        self._connection = FakeConnection(pgvector_version)

    @asynccontextmanager
    async def connect(self) -> AsyncIterator[FakeConnection]:
        yield self._connection


@pytest.fixture
def app_client() -> Iterator[TestClient]:
    with TestClient(create_app()) as client:
        yield client


def use_engine(client: TestClient, engine: object) -> None:
    client.app.dependency_overrides[get_engine] = lambda: engine


def test_ok_when_database_and_pgvector_are_ready(app_client: TestClient):
    use_engine(app_client, FakeEngine(pgvector_version="0.8.7"))

    response = app_client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "database_connected": True,
        "pgvector_version": "0.8.7",
        "detail": None,
    }


def test_degraded_when_pgvector_is_not_enabled(app_client: TestClient):
    use_engine(app_client, FakeEngine(pgvector_version=None))

    body = app_client.get("/api/health").json()

    assert body["status"] == "degraded"
    assert body["database_connected"] is True
    assert "alembic upgrade head" in body["detail"]


def test_degraded_without_leaking_details_when_database_is_unreachable(app_client: TestClient):
    # Nothing listens on port 1, so this is a real refused connection.
    unreachable = create_async_engine("postgresql+asyncpg://secret_user:secret_pw@127.0.0.1:1/db")
    use_engine(app_client, unreachable)

    response = app_client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["database_connected"] is False
    assert "secret" not in response.text
