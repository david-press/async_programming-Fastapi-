from fastapi import FastAPI

app = FastAPI()

from fastapi import FastAPI
from app.routers.dashboard_router import router as dashboard_router

app = FastAPI()

app.include_router(dashboard_router)