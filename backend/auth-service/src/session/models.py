from datetime import datetime, timezone

from database.base import Base


import typing


from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import ForeignKey, DateTime, func

from typing import List

if typing.TYPE_CHECKING:
    from accounts.models import Accounts
    from tokens.models import RefreshToken


class Session(Base):

    __tablename__= 'session'

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey('accounts.id'))
    
    user: Mapped["Accounts"] = relationship(back_populates='sessions')

    refresh_tokens: Mapped[List["RefreshToken"]] = relationship(back_populates='session')

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    expired_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    revoked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True ,default=None)

