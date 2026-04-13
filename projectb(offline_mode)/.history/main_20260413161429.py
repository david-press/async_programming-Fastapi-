from fastapi import FastAPI
from app.router.dashboard import router as dashboard_router
r

app = FastAPI()

app.include_router(dashboard_router)
