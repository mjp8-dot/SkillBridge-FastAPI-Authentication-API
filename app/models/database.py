from datetime import datetime, timezone
from uuid import UUID
from sqlmodel import SQLModel, Field

class _User(SQLModel, table=True):

    id : int | None = Field(default=None, primary_key=True)
    name : str
    email : str = Field(unique=True, index=True)
    username : str = Field(unique=True, index=True)
    password : str
    bio : str | None = None
    location : str | None = None
    is_active : bool = Field(default=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )   

class BlackList(SQLModel, table=True):

    jti :  UUID = Field(primary_key=True)
    