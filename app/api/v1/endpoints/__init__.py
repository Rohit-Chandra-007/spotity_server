from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.songs import router as songs_router

__all__ = ["auth_router", "songs_router"]
