from datetime import datetime, timezone

from database.base import Base

import typing

from typing import List

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer,  func, ForeignKey, DateTime


if typing.TYPE_CHECKING:
    from session.models import Session

class Accounts(Base):
    __tablename__ = 'accounts'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    username: Mapped[str] = mapped_column(String(30))

    hash_password: Mapped[str] = mapped_column(String)

    role_id: Mapped[int] = mapped_column(ForeignKey('role.id'), default=2)

    role: Mapped['Role'] = relationship(back_populates='users')

    email: Mapped[str] = mapped_column(String)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    sessions: Mapped[List["Session"]] = relationship(back_populates='user')



# ============================== Таблица ролей

class Role(Base):
    __tablename__ = 'role'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    
    title: Mapped[str] = mapped_column(String)
    
    users: Mapped[List['Accounts']] = relationship(back_populates='role')

# ============================== Таблица разрешений

class Permissions(Base):
    __tablename__ = 'permissions'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    
    title: Mapped[str] = mapped_column(String)


# ============================= Таблица связи роли и разрешения

class Role_permission(Base):
    __tablename__ = 'role_permission'
    
    role_id: Mapped[int] = mapped_column(ForeignKey('role.id'), primary_key=True)
    
    permission_id: Mapped[int] = mapped_column(ForeignKey('permissions.id'), primary_key=True)