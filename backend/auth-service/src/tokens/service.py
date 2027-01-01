import jwt
import uuid
import os
from dotenv import load_dotenv
import hashlib

from sqlalchemy.ext.asyncio import AsyncSession

from datetime import timedelta, UTC, timezone, datetime


from .models import RefreshToken

load_dotenv()

ACCESS_SECRET_KEY = os.getenv('ACCESS_SECRET_KEY')
REFRESH_SECRET_KEY = os.getenv('REFRESH_SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')




def create_access_token(data: dict, expire_delta: timedelta | None = None) -> str:
    access_jti = str(uuid.uuid4())
    to_encode = data.copy()
    if expire_delta:
        expire = datetime.now(UTC) + expire_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({
        'exp': expire,
        'jti': access_jti
    })
    access_token = jwt.encode(to_encode, ACCESS_SECRET_KEY, ALGORITHM)
    return access_token


def create_refresh_token(session_id: int, data: dict, expire_delta: timedelta | None = None) -> tuple[str, datetime]:
    refresh_jti = str(uuid.uuid4())
    to_encode = data.copy()
    if expire_delta:
        expire = datetime.now(UTC) + expire_delta
    else:
        expire = datetime.now(UTC) + timedelta(days=15)
    to_encode.update({
        'exp': expire,
        'session_id': session_id,
        'jti': refresh_jti
    })
    refresh_token = jwt.encode(to_encode, REFRESH_SECRET_KEY, ALGORITHM)
    return (refresh_token, expire)


def hash_refresh_token(refresh_token: str) -> str:
    byte_refresh_token = refresh_token.encode()
    to_hash = hashlib.sha256()
    to_hash.update(byte_refresh_token)
    return to_hash.hexdigest()


async def save_refresh_token(session_id: int, token_hash: str, expired_at: datetime, session: AsyncSession):
    new_refresh_token = RefreshToken(
        session_id = session_id,
        hash = token_hash,
        expired_at = expired_at
    )
    session.add(new_refresh_token)
