from fastapi import HTTPException, status

from database.session import SessionDep

from .security import verify_password, get_passowrd_hash

from accounts.utils import get_user
from accounts.models import Accounts
from accounts.schemas import RegisterShema


async def authenticate(username: str, password: str, session: SessionDep):
    user = await get_user(username=username, session=session)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Ошибка в логине или пароле'
        )
    if not verify_password(password, user.hash_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Неправильно введенный пароль'
        )
    return user


async def register_user(username: str, email: str, password: str, session: SessionDep):
    exist_user = await get_user(
        username=username,
        session=session
    )
    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Пользователь с таким username уже есть'
        )
    new_user = Accounts(
        username = username,
        email = email,
        hash_password = get_passowrd_hash(password)
    )
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


    