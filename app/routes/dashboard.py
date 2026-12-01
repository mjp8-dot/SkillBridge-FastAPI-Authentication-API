from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.get_user import get_user_data
from typing import Annotated

dashboard_router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@dashboard_router.get("/")
async def get_dashboard(user: Annotated[dict, Depends(get_user_data)]):
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "message": f"Welcome to your dashboard, {user.username}!",
        "account" : {
            "username": user.username,
            "email": user.email,
        },
        "account_status" : user.is_active
    }