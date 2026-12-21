from typing import Annotated

from fastapi import APIRouter, Depends

from .schemas import UserPublicSchema

from .utils import get_current_user

from .models import Users

user_router = APIRouter()


@user_router.get('/users/me', response_model=UserPublicSchema)
async def read_me(user: Annotated[Users, Depends(get_current_user)]):
    return user