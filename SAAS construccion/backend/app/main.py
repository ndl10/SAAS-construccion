from fastapi import FastAPI

from app.core.config import settings
from app.interfaces.api.v1.router import api_router


def create_application() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        debug=settings.app_debug,
        version="0.1.0",
        docs_url="/docs",
    )
    app.include_router(api_router, prefix="/api/v1")
    return app


app = create_application()
