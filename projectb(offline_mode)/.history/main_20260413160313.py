from fastapi import FastAPI
from app.router.dashboard import router as dashboard_router
from app.routers.mock_router import router as mock_router

app = FastAPI()

app.include_router(dashboard_router)