from fastapi import APIRouter

from src.api.test import router as test_router

routers = (
    test_router,
)

main_router = APIRouter()

for router in routers:
    main_router.include_router(router)