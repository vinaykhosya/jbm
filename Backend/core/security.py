from datetime import datetime, timedelta, timezone
from typing import Any
from fastapi.exceptions import HTTPException
import jwt,time
from passlib.context import CryptContext
from fastapi import status
from configs.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


ALGORITHM = "HS256"


def create_access_token(subject: str | Any ) -> str:
    try:
        # expire = datetime.now(timezone.utc) + timedelta(hours=12)
        payload = {
    "user_id": subject,
    "expires": time.time() + 12 * 60 * 60
}
        token = jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm='HS256')
        return token
    except Exception as ex:
        print(ex)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )




def decodeJWT(token: str) -> dict | None:
    try:
        decoded_token = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=['HS256'])
        
        if decoded_token["expires"] <= time.time():
            return None  # Token is expired
        return decoded_token
    except Exception as e:
        print(f"Error decoding token: {e}")  
        return None