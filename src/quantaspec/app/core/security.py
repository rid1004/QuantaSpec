from datetime import UTC, datetime, timedelta
from typing import Any

import jwt
from pwdlib import PasswordHash

from quantaspec.app.core.config import get_settings

password_hash = PasswordHash.recommended()

def hash_pass(password:str):
    return password_hash.hash(password)

def verify_pass(password: str,hashed:str):
    return password_hash.verify(password,hashed)

def create_access_token(user_id:str):
    settings = get_settings()

    now=datetime.now(UTC)

    payload = {
        'sub': user_id,
        'iat': now,
        'exp': now + timedelta(minutes=settings.ACCESS_TOKEN_MINUTES)
    }

    return jwt.encode(payload,settings.JWT_SECRET.get_secret_value(),algorithm=settings.JWT_ALGORITHM)

def decode_access_token(token: str):
    settings = get_settings()
    
    try:
        return jwt.decode(
            token,
            settings.JWT_SECRET.get_secret_value(),
            algorithms=[settings.JWT_ALGORITHM]
        )
    except jwt.InvalidTokenError:
        return None
        