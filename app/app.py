from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db import models  # noqa: F401
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):

    if settings.DEV_RESET_DB:
        Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    yield


def create_app() -> FastAPI:

    webapp = FastAPI(title="Server API", version="1.0.0", lifespan=lifespan)

    webapp.include_router(api_router)

    return webapp


app = create_app()
