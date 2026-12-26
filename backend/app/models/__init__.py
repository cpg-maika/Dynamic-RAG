"""Import every table here so Alembic can see it when it compares models to the database."""

from app.models.base import Base
from app.models.collection import Collection

__all__ = ["Base", "Collection"]
