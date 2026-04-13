from fastapi import APIRouter
import time
from app.services.async_services import fetch_all_data

router = APIRouter(prefix="/api/v1/dashboard" , tags=["dashboards"])


@router.get("/")
async def get_dashboard():
    start = time.time()
    """
    Async endpoint:
    -must use async def
    -must await services
    """

    data = await fetch_all_data()
    print("Execution time:" , time.time() - start)
    return data