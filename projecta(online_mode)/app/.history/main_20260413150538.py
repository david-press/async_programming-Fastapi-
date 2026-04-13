from fastapi import FastAPI
from app.routers.dashboard_router import router as 

app = FastAPI()

app.include_router(dashboard_router.router)