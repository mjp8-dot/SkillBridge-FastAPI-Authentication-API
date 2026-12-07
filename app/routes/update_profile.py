
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from rich import print

from app.dependencies.get_user import get_user_data
from app.dependencies.token_data import get_token_data
from app.models.database import _User
from app.models.schema import UpdateProfile
from app.services.sessions import get_session
from app.services.jti import check_jti
from app.services.emails.email_handler import EmailHandler


UserDep = Annotated[_User, Depends(get_user_data)]

update_router = APIRouter(
    prefix="/profile",
    tags=["Update Profile"]
)


@update_router.patch("/update")
async def update_profile(
    background_tasks: BackgroundTasks,
    user: UserDep,
    updated_data: UpdateProfile,
    session: Annotated[AsyncSession, Depends(get_session)],
    token_data: Annotated[dict, Depends(get_token_data)]
):

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    is_blacklisted = await check_jti(token_data.get("jti"), session)

    if is_blacklisted:
        raise HTTPException(
            status_code=401,
            detail="Please log in again."
        )

    update_data = updated_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No profile fields provided for update."
        )

    for key, value in update_data.items():
        setattr(user, key, value)

    await session.commit()
    await session.refresh(user)

    print(
        f"[bold green]User {user.username} updated their profile successfully.[/bold green]"
    )

    email_handler = EmailHandler()

    background_tasks.add_task(
        email_handler.send_update_profile_email,
        user.username,
        user.email,
        update_data
    )

    return {
        "message": "Profile updated successfully",
        "updated_profile": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "created_at": user.created_at,
            "bio": user.bio,
            "location": user.location,
            "is_active": user.is_active
        }
    }
