from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from app.models.database import _User
from app.models.schema import UserCreate, UserRead
from app.services.sessions import get_session
from app.services.emails.email_handler import EmailHandler
from sqlmodel import select
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone


signup_router = APIRouter(
    prefix="/signup",
    tags=["signup"]
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


@signup_router.post("/", response_model=UserRead)
async def signup_user(
    user_data: UserCreate,
    background_tasks: BackgroundTasks,
    session: AsyncSession = Depends(get_session)
):

    user_data = user_data.model_dump()

    existing_email = await session.scalar(
        select(_User).where(_User.email == user_data["email"])
    )

    existing_username = await session.scalar(
        select(_User).where(_User.username == user_data["username"])
    )

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists."
        )

    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="User with this username already exists."
        )

    if user_data["password"] != user_data["confirm_password"]:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match."
        )

    del user_data["confirm_password"]

    user_data["password"] = pwd_context.hash(user_data["password"])
    user_data["created_at"] = datetime.now(timezone.utc)

    user = _User(**user_data)

    session.add(user)
    await session.commit()
    await session.refresh(user)

    # Schedule welcome email
    email_handler = EmailHandler()

    background_tasks.add_task(
        email_handler.send_signup_email,
        user.username,
        user.email
    )

    return user