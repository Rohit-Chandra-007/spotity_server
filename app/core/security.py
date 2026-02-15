import bcrypt
import jwt

from app.core.config import settings


def password_hash(password: str) -> str:
    hashed_bytes = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    return hashed_bytes.decode("utf-8")


def password_matches(password: str, password_hash_value: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), password_hash_value.encode("utf-8"))


def create_access_token(user_id: str) -> str:
    return jwt.encode(
        {"id": user_id}, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM
    )


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
