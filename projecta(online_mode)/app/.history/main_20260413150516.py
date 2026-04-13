from fastapi import FastAPI
from app.routers.da import dashboard_router

app = FastAPI()

app.include_router(dashboard_router.router)