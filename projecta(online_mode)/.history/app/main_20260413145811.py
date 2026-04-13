from fastapi import FastAPI
from app.router.d import dashboard_router

app = FastAPI()

app.include_router(dashboard_router)