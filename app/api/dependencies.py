from collections.abc import Generator

from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.middleware.auth_middleware import auth_middleware


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


__all__ = ["get_db", "auth_middleware"]
