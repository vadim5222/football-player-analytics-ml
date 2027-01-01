from datetime import datetime, UTC, timedelta

from sqlalchemy.ext.asyncio import AsyncSession

from .models import Session




async def create_session(user_id: int, db_session: AsyncSession) -> int:
    new_session = Session(
        user_id = user_id,
        expired_at = datetime.now(UTC) + timedelta(days=20)
    )
    db_session.add(new_session)
    await db_session.flush()
    return new_session.id