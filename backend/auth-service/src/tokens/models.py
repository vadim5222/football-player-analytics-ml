import typing

from typing import List


from database.base import Base

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, func, ForeignKey


if typing.TYPE_CHECKING:
    from session.models import Session


class RefreshToken(Base):
    __tablename__ = 'refresh_token'
    id: Mapped[int] = mapped_column(primary_key=True)

    session_id: Mapped[int] = mapped_column(ForeignKey('session.id'))
    session: Mapped["Session"] = relationship(back_populates='refresh_tokens')

    hash: Mapped[str] 

    created_at: Mapped[DateTime] = mapped_column(server_default=func.sysdate())

    expired_at: Mapped[DateTime]

    used_at: Mapped[DateTime]