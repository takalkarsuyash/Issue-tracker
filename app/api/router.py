from fastapi import APIRouter
from app.api.issues import router as issues_router
from app.api.reports import router as reports_router

api_router = APIRouter()

api_router.include_router(
    issues_router,
    prefix="/issues",
    tags=["Issues"]
)

api_router.include_router(
    reports_router,
    prefix="/reports",
    tags=["Reports"]
)

from app.api.users import router as users_router
api_router.include_router(
    users_router,
    prefix="/users",
    tags=["Users"]
)
