import asyncio
from fastapi import APIRouter

router = APIRouter(prefix="/mock", tags=["mock"])

@router.get("/mock/users")
async def mock_users():
    await asyncio.sleep(2)  # simulate delay
    return {"users": ["chris", "Enwort","Hadassah"]}    

@router.get("/mock/orders")
async def mock_orders():
    await asyncio.sleep(3)
    return {"orders": [1, 2, 3]}

@router.get("/mock/countries")
async def mock_countries():
    await  asyncio.sleep(4)
    return {"countries" : ["Nigeria", "Ghana" , "Japan"]}
