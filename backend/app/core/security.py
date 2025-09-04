from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def _create_token(sub: str, expires_delta: timedelta, token_type: str):
    now = datetime.now(timezone.utc)
    payload = {"sub": sub, "type": token_type, "iat": int(now.timestamp()), "exp": int((now+expires_delta).timestamp())}
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALG)

def create_access_token(sub: str):
    return _create_token(sub, timedelta(minutes=settings.ACCESS_TOKEN_EXPIRES_MIN), "access")

def create_refresh_token(sub: str):
    return _create_token(sub, timedelta(days=settings.REFRESH_TOKEN_EXPIRES_DAYS), "refresh")

def decode_token(token: str):
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALG])
    except JWTError:
        return None
