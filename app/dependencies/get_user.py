from app.dependencies.token_data import get_token_data
from app.models.database import _User
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException


async def get_user_data(
        token_data: dict = Depends(get_token_data),
        session: AsyncSession = Depends(get_session)
    ):


    if not token_data:
        raise HTTPException(status_code=401, detail="Token data is missing")

    user_id = token_data.get("id")

    if not user_id:
        raise HTTPException(status_code=401, detail="User ID is missing in token data")

    user = await session.get(_User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user