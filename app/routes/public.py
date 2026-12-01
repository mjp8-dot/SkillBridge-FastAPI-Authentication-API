from fastapi import APIRouter, Depends, HTTPException
from app.models.database import _User
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.database import _User

public_router = APIRouter(
    prefix="/users",
    tags=["Public"]
    )

@public_router.get("/{user_id}")
async def get_user_profile(user_id: int, session: AsyncSession = Depends(get_session)):

    user = await session.get(_User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": user.id,
        "username": user.username,
        "bio" : user.bio,
        "location" : user.location,
    }