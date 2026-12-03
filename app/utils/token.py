from jwt import encode, decode, ExpiredSignatureError, InvalidTokenError
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os
from uuid import uuid4

load_dotenv()

secret_key = os.getenv("JWT_SECRET_KEY")

def generate_access_token(data: dict, expires_delta : timedelta = timedelta(days=1)) :

    payload = data.copy()

    expire = datetime.now(timezone.utc) + expires_delta

    payload["jti"] = str(uuid4())  # Generate a unique identifier for the token

    payload["exp"] = expire

    token = encode(payload, secret_key, algorithm="HS256")

    return token


async def decode_access_token(token: str):
    try:
        payload = decode(token, secret_key, algorithms=["HS256"])

        return payload
    
    except ExpiredSignatureError:

        raise ExpiredSignatureError("Token has expired. Please log in again.")
    
    except InvalidTokenError:

        raise InvalidTokenError("Invalid token. Please log in again.")