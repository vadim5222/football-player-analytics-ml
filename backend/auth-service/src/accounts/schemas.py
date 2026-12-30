from pydantic import BaseModel, EmailStr




class Base(BaseModel):
    username: str
    email: EmailStr


class RegisterShema(Base):
    password: str


class PublicSchema(Base):
    id: int