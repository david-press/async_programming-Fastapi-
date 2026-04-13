import asyncio
import httpx
from fastapi import APIRouter

router = APIRouter()


@router.get("/mock/users")
async def mock_users():
    await asyncio.sleep(2)  # simulate delay
    return {"users": ["chris", "Enwort"]}    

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
        "users": "https://jsonplaceholder.typicode.com/users",
        "posts": "https://jsonplaceholder.typicode.com/posts",
        "todos": "https://jsonplaceholder.typicode.com/todos"
        # "users": "http://127.0.0.1:8000/mock/users",
        # "orders": "http://127.0.0.1:8000/mock/orders"
    }