from fastapi import FastAPI
from app.routerz.dashboard_router import router as  dashboard_router

app = FastAPI()

app.include_router(dashboard_router)