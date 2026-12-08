from pydantic import BaseModel

class UserBase(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str


class UserRegisterSchema(UserBase):
    password: str

class UserPublicSchema(UserBase):
    id: int

    