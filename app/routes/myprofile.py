from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.get_user import get_user_data
from typing import Annotated

profile_router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

useDep = Annotated[dict, Depends(get_user_data)]

@profile_router.get("/")
async def get_profile(user: useDep):

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at,
        "bio" : user.bio,
        "location" : user.location,
        "is_active" : user.is_active
    }