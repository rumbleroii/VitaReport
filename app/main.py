from fastapi import FastAPI

from app.core.config import get_settings
from app.views import api_router


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, version=settings.app_version)
    app.include_router(api_router)
    return app


app = create_app()
