from fastapi import APIRouter, HTTPException, status

from .security import get_passowrd_hash

from users.models import Users

from database.session import SessionDep

from users.schemas import UserRegisterSchema, UserPublicSchema
from users.utils import get_user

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
