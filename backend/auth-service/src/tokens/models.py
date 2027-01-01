import typing


from datetime import datetime, timezone

from typing import List


from database.base import Base

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, func, ForeignKey


from sqlalchemy import String

if typing.TYPE_CHECKING:
    from session.models import Session


class RefreshToken(Base):
    __tablename__ = 'refresh_token'
    id: Mapped[int] = mapped_column(primary_key=True)

    session_id: Mapped[int] = mapped_column(ForeignKey('session.id'))
    
    session: Mapped["Session"] = relationship(back_populates='refresh_tokens')

    hash: Mapped[str] = mapped_column(String(64))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    expired_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    used_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True, default=None)