from database.base import Base

from sqlalchemy.orm import Mapped, mapped_column


class Users(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str]
    last_name: Mapped[str]
    username: Mapped[str] = mapped_column(unique=True)
    hash_password: Mapped[str]
    email: Mapped[str]

    