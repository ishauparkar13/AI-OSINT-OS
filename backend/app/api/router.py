from fastapi import APIRouter

from app.api.endpoints.health import router as health_router
from app.api.endpoints.identity import router as identity_router
from app.features.auth.routes import router as auth_router


api_router = APIRouter()

api_router.include_router(health_router)
api_router.include_router(auth_router)
api_router.include_router(identity_router)