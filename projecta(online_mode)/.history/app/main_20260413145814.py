from fastapi import FastAPI
from app.router.dashboard_router import dashboard_router

app = FastAPI()

app.include_router(dashboard_router)