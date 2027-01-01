from .models import Accounts

from database.session import SessionDep

from sqlalchemy import select

async def get_user(username: str, session: SessionDep):
    query = select(Accounts).where(username == Accounts.username)
    result = await session.execute(query)
    user = result.scalar_one_or_none()
    return user