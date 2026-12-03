from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.get_user import get_user_data
from app.dependencies.token_data import get_token_data
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from app.models.database import _User
from app.services.jti import check_jti
from app.services.sessions import get_session

profile_router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

@profile_router.get("/")
async def get_profile(
    user: Annotated[_User, Depends(get_user_data)],
    token : Annotated[dict, Depends(get_token_data)],
    session: Annotated[AsyncSession, Depends(get_session)]
):

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    is_blacklisted = await check_jti(token.get("jti"), session)

    if is_blacklisted:
        raise HTTPException(
            status_code=401,
            detail=" Please log in again."
        )
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at,
        "bio" : user.bio,
        "location" : user.location,
        "is_active" : user.is_active
    }