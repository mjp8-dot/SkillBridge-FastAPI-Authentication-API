from fastapi import APIRouter, Depends, HTTPException
from app.models.database import _User
from app.models.schema import UserCreate, UserRead
from app.services.sessions import get_session
from sqlmodel import select
from passlib.context import CryptContext
from rich import print
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone


signup_router = APIRouter(
    prefix="/signup",
    tags=["signup"]
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")  

@signup_router.post("/", response_model = UserRead)
async def signup_user(user_data: UserCreate, session : AsyncSession = Depends(get_session)):

    # Checking if the user already exits in the database

    user_data = user_data.model_dump()  # Convert Pydantic model to dictionary

    # Check if the email or username already exists in the database

    existing_email = await session.scalar(
        select(_User).where(_User.email == user_data['email'])
        )

    # Check if the username already exists in the database

    existing_username = await session.scalar(
        select(_User).where(_User.username == user_data['username'])
        )

    if existing_email:
        raise HTTPException(status_code=400, detail="User with this email already exists.")

    if existing_username:
        raise HTTPException(status_code=400, detail="User with this username already exists.")

    # Check if the passwords match

    if user_data['password'] != user_data['confirm_password']:
        raise HTTPException(status_code=400, detail="Passwords do not match.")

    del user_data['confirm_password']  # Remove confirm_password before saving to database

    # Hash the password before saving
    user_data['password'] = pwd_context.hash(user_data['password'])

    user_data['created_at'] = datetime.now(timezone.utc)  # Add created_at timestamp

    user = _User(**user_data)  # Create a new _User instance

    session.add(user)  # Add the new user to the session
    await session.commit()

    print(f"[green]User {user.username} signed up successfully![/green]")

    return user  # Return the user data as a response