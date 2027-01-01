from pydantic import BaseModel, EmailStr




class BaseSchema(BaseModel):
    username: str
    email: EmailStr


class RegisterShema(BaseSchema):
    password: str


class PublicSchema(BaseSchema):
    id: int