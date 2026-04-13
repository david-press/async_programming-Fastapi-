from fastapi import FastAPI
from app.router.dashboard import router as dashboard_router
from app.router.mock_api import router as mock_router

app = FastAPI()

app.include_router(dashboard_router)

app.include_router(mock_router)