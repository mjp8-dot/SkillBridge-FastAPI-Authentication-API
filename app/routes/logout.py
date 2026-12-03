from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from app.services.jti import check_jti
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.token_data import get_token_data
from app.models.database import _User, BlackList

logout_router = APIRouter(
    prefix="/logout",
    tags=["logout"]
)

@logout_router.post("/")
async def logout_user(
    session: Annotated[AsyncSession, Depends(get_session)], 
    user: Annotated[dict, Depends(get_token_data)],
    token : Annotated[dict, Depends(get_token_data)]
):

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    is_blacklisted = await check_jti(token.get("jti"), session)

    if is_blacklisted:
        raise HTTPException(
            status_code=401,
            detail=" You are already logged out."
        )

    jti = user.get("jti")  # Assuming you have a way to get the JWT ID (jti) from the user or token

    blacklisted_token = BlackList(jti=jti)

    session.add(blacklisted_token)

    await session.commit()

    return {
        "message": "User logged out successfully"
    }