from fastapi import FastAPI
from app.routers.dashboard_router import router

app = FastAPI()

app.include_router(dashboard_router.router)