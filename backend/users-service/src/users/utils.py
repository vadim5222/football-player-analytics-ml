import jwt
import os
from typing import Annotated
from dotenv import load_dotenv

from jwt.exceptions import InvalidTokenError

from sqlalchemy import select


from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer



from tokens.schemas import TokenData

from .models import Users

from database.depends import SessionDep

load_dotenv()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')


ACCESS_SECRET_KEY = os.getenv('ACCESS_SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')


async def get_user(username: str, session: SessionDep):
    query = select(Users).where(username == Users.username)
    result = await session.execute(query)
    user = result.scalar_one_or_none()
    return user


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep):
    try:
        payload = jwt.decode(token, ACCESS_SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get('sub')
        if not username:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Вы не авторизованы'
            )
        token_data = TokenData(username=username)
        user = await get_user(username=token_data.username, session=session)
        return user
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Вы не авторизованы'
            )

