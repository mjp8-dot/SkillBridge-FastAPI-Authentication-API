from pydantic import BaseModel, Field, EmailStr, ConfigDict
from enum import Enum
from datetime import datetime

class UserBase(BaseModel):
    name: str = Field(..., example="John Doe")
    email: EmailStr = Field(..., example="example@example.com")
    username: str = Field(..., example="johndoe")
    password: str = Field(..., example="password123")
    confirm_password: str = Field(..., example="password123")
    bio: str | None = Field(default=None, example="A brief description of the user.")
    location: str | None = Field(default=None, example="New York")


class UserCreate(UserBase):
    pass


class UserRead(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    username: str
    bio: str | None = None
    location: str | None = None
    is_active: bool
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class Login(BaseModel):
    username : str
    password: str

class UpdateProfile(BaseModel):
    name: str | None = Field(default=None, example="John Doe")
    bio : str | None = Field(default=None, example="A brief description of the user.")
    location : str | None = Field(default=None, example="New York")