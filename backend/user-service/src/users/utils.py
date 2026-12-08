from sqlalchemy import select

from .models import Users

from database.session import SessionDep


async def get_user(username: str, session: SessionDep):
    query = select(Users).where(username == Users.username)
    result = await session.execute(query)
    user = result.scalar_one_or_none()
    return user

