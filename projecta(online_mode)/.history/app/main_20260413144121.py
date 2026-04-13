from fastapi import FastAPI
from app.routers import dashboard_router

app = FastAPI()

app.