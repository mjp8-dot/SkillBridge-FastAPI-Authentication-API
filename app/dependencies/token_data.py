from fastapi import Depends, HTTPException
from app.utils.bearer import oauth2_scheme
from app.utils.token import decode_access_token

async def get_token_data(
    token: str = Depends(oauth2_scheme)
):
    try:
        token_data = await decode_access_token(token)
        return token_data

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
            headers={"WWW-Authenticate": "Bearer"}
        )