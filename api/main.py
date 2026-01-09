from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from api.lifespan import lifespan
from api.routers.health import router as health_router
from api.routers.user.loyalty import router as user_loyalty
from api.routers.admin.loyalty import router as admin_loyalty
from api.routers.user.auth import router as auth_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="Loyalty API",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "https://app.bozdyrevdev.ru",
            "http://localhost:5173",  # для локальной разработки
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health_router, prefix="/api/v1")
    app.include_router(user_loyalty, prefix="/api/v1")
    app.include_router(admin_loyalty, prefix="/api/v1")
    app.include_router(auth_router, prefix="/api/v1")

    return app

app = create_app()

