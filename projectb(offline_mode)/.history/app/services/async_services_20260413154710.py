import asyncio
import httpx
from fastapi import APIRouter

router = APIRouter()


async def fetch_api(url:str):

    async with httpx.AsyncClient() as client:
        response = await client.get(url) #non blocking
        return response.json()

@router.get("/mock/users")
async def mock_users():
    await asyncio.sleep(2)  # simulate delay
    return {"users": ["chris", "Enwort"],"Hadassah"}    

@router.get("/mock/orders")
async def mock_orders():
    await asyncio.sleep(3)
    return {"orders": [1, 2, 3]}

@router.get("/mock/countries")
async def mock_countries():
    await  asyncio.sleep(4)
    return {"countries" : ["Nigeria", "Ghana" , "Japan"]}

async def fetch_all_data():
    local_urls = {

        "users": "http://127.0.0.1:8000/mock/users",
        "orders": "http://127.0.0.1:8000/mock/orders",
        "countries" : "http://127.0.0.1:8000/mock/countries"
    }

    tasks = [fetch_api(url) for url in local_urls.values()]

    results = await asyncio.gather(*tasks)

    return {
        "users": results[0],
        "orders": results[1],
        "countries": results[2]
    }