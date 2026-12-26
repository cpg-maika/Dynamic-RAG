from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncEngine

from app.core.database import get_engine
from app.schemas.health import HealthResponse
from app.services.health import check_health

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
async def read_health(engine: Annotated[AsyncEngine, Depends(get_engine)]) -> HealthResponse:
    return await check_health(engine)
