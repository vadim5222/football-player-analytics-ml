import jwt
import os
from dotenv import load_dotenv


from datetime import timedelta, UTC, timezone, datetime

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')


def create_access_token(data: dict, expire_delta: timedelta | None = None):
    to_encode = data.copy()
    if expire_delta:
        expire = datetime.now(UTC) + expire_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({
        'exp': expire
    })
    token = jwt.encode(to_encode, SECRET_KEY, ALGORITHM)
    return token