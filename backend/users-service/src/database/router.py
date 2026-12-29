from fastapi import APIRouter

from .session import engine

from .base import Base


database_router = APIRouter()


@database_router.post('/setup_database')
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {
        'message':'БД сервиса пользователей готова'
    }