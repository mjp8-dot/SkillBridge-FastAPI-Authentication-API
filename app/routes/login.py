
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from sqlmodel import select
from fastapi.security import OAuth2PasswordRequestForm
from rich import print

from app.models.database import _User
from app.models.schema import Token
from app.services.sessions import get_session
from app.utils.token import generate_access_token
from app.services.emails.email_handler import EmailHandler


login_router = APIRouter(
    prefix="/login",
    tags=["login"]
)


@login_router.post("/", response_model=Token)
async def login_user(
    background_tasks: BackgroundTasks,
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session)
):

    username = form_data.username
    password = form_data.password

    user = await session.scalar(
        select(_User).where(_User.username == username)
    )

    if not user or not CryptContext(
        schemes=["bcrypt"],
        deprecated="auto"
    ).verify(password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive. Please contact support."
        )

    token = generate_access_token({
        "id": user.id,
        "username": user.username,
    })

    print(
        f"[bold green]User {user.username} logged in successfully.[/bold green]"
    )

    login_time = datetime.now()

    email_handler = EmailHandler()

    background_tasks.add_task(
        email_handler.send_login_email,
        user.username,
        user.email,
        login_time
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
