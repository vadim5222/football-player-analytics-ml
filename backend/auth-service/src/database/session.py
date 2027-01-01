import os
from typing import Annotated
from dotenv import load_dotenv

from .base import Base
from accounts.models import Accounts, Role, Role_permission, Permissions
from session.models import Session
from tokens.models import RefreshToken

from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession

load_dotenv()
database_router = APIRouter()

DATABASE_URL=os.getenv('DATABASE_URL')
engine = create_async_engine(DATABASE_URL)

new_session = async_sessionmaker(engine, expire_on_commit=False)

async def get_session():
    async with new_session() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_session)]


@database_router.post('/setup-database')
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {
        'message':'База данных готова'
    }