from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.get_user import get_user_data
from app.dependencies.token_data import get_token_data
from typing import Annotated
from app.services.jti import check_jti
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession

dashboard_router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@dashboard_router.get("/")
async def get_dashboard(
        _user: Annotated[dict, Depends(get_user_data)], 
        token_data: Annotated[dict, Depends(get_token_data)],
        session: Annotated[AsyncSession, Depends(get_session)]
        ):

    is_blacklisted = await check_jti(token_data.get("jti"), session)

    if not _user:
        raise HTTPException(status_code=404, detail="User not found")

    if is_blacklisted:
        raise HTTPException(
            status_code=401,
            detail=" Please log in again."
        )
    
    return {
        "message": f"Welcome to your dashboard, {_user.username}!",
        "account" : {
            "username": _user.username,
            "email": _user.email,
        },
        "account_status" : _user.is_active
    }