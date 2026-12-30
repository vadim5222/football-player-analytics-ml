

from fastapi import HTTPException, status

from database.session import SessionDep

from .security import verify_password

from accounts.utils import get_user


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


    