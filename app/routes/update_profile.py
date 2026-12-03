from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from rich import print

from app.dependencies.get_user import get_user_data
from app.models.database import _User
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.schema import UpdateProfile
from app.dependencies.token_data import get_token_data
from app.services.jti import check_jti


UserDep = Annotated[_User, Depends(get_user_data)]

update_router = APIRouter(
    prefix="/profile",
    tags=["Update Profile"]
)


@update_router.patch("/update")
async def update_profile(
    user: UserDep,
    updated_data: UpdateProfile,
    session: Annotated[AsyncSession, Depends(get_session)],
    token_data : Annotated[dict, Depends(get_token_data)]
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
            detail=" Please log in again."
        )

    # Convert Pydantic model into a dictionary
    update_data = updated_data.model_dump(
        exclude_unset=True
    )

    # Update user attributes
    for key, value in update_data.items():
        setattr(user, key, value)

    # Save changes
    await session.commit()

    # Refresh updated user
    await session.refresh(user)

    print(
        f"[bold green]User {user.username} updated their profile successfully.[/bold green]"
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