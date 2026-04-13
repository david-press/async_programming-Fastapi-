import asyncio
import httpx
from fastapi import APIRouter

router = APIRouter()


async def fetch_api(url:str):

    async with httpx.AsyncClient() as client:
        response = await client.get(url) #non blocking
        return response.json()


async def fetch_api(url: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)

        if response.status_code != 200:
            return {"error": f"{url} not reachable"}

        return response.json()
    
    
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