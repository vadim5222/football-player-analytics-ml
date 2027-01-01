import os
from dotenv import load_dotenv


from typing import Annotated
from datetime import timedelta

from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import Response


from .security import get_passowrd_hash
from .service import authenticate

from accounts.models import Accounts
from accounts.schemas import RegisterShema, PublicSchema
from accounts.utils import get_user


from tokens.service import (
    create_access_token,
    create_refresh_token,
    hash_refresh_token,
    save_refresh_token
)
from tokens.schemas import Token

from database.session import SessionDep


from session.service import create_session

load_dotenv()


SESSION_EXPIRE_DAYS = os.getenv('SESSION_EXPIRE_DAYS')

auth_router = APIRouter()


@auth_router.post('/register', response_model=PublicSchema)
async def register(user: RegisterShema, session: SessionDep):
    exist_user = await get_user(username=user.username, session=session)
    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Такой пользователь уже есть'
        )
    new_user = Accounts(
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
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Неправильный логин или пароль'
                )
        new_session = await create_session(
            user_id=user.id,
            db_session=session
        )


        access_token_expire = timedelta(minutes=15)
        access_token = create_access_token(data={
            'sub': str(user.id)
        }, expire_delta=access_token_expire)


        refresh_token = create_refresh_token(
            session_id=new_session,
            data={
                'sub': str(user.id)
            }
        )

        refresh, expired_at = refresh_token

        hash_token = hash_refresh_token(
            refresh_token=refresh
        )

        await save_refresh_token(
            session_id=new_session,
            token_hash=hash_token,
            expired_at=expired_at,
            session=session
        )

        await session.commit()
    
    except HTTPException:
        await session.rollback()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Неправильный логин или пароль'  
            )
    except Exception:
        await session.rollback()
        raise 
    response.set_cookie(
            key='access_token',
            value=access_token,
            max_age=900,
            httponly=True,
            samesite='lax'
        )
    return Token(access_token=access_token, refresh_token=refresh, token_type='bearer')

    
