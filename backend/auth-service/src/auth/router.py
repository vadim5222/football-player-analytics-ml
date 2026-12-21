from typing import Annotated
from datetime import timedelta

from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import Response


from .security import get_passowrd_hash
from .service import authenticate

from users.models import Users
from users.schemas import UserRegisterSchema, UserPublicSchema
from users.utils import get_user


from tokens.service import create_access_token
from tokens.schemas import Token

from database.session import SessionDep


auth_router = APIRouter()


@auth_router.post('/register', response_model=UserPublicSchema)
async def register(user: UserRegisterSchema, session: SessionDep):
    exist_user = await get_user(username=user.username, session=session)
    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Такой пользователь уже есть'
        )
    new_user = Users(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        hash_password=get_passowrd_hash(user.password),
        email=user.email
    )
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


@auth_router.post('/login')
async def login(session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()], response: Response) -> Token:
    try:
        user = await authenticate(username=form_data.username, password=form_data.password, session=session)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Неправильный логин или пароль'
                )
        access_token_expire = timedelta(minutes=15)
        access_token = create_access_token(data={
            'sub': user.username
        }, expire_delta=access_token_expire)
        response.set_cookie(
            key='access_token',
            value=access_token,
            max_age=timedelta(minutes=15),
            httponly=True,
            samesite='lax'
        )
        return Token(access_token=access_token, token_type='bearer')
    except HTTPException:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Неправильный логин или пароль'  
            )

    
