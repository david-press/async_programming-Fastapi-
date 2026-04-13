import httpx #no need  for requests
import asyncio
from fastapi import APIRouter

router = APIRouter()


async def fetch_api(url:str):
    """
    -to make async HTTP request
    - return JSON request
    -async is to allow events loop switch task during waiting

    """
    async with httpx.AsyncClient() as client:
        response = await client.get(url) #non blocking
        return response.json()

#local mock api
@router.get("/mock/users")
async def mock_users():
    await asyncio.sleep(2)  # simulate delay
    return {"users": ["David", "Angel"]}    

@router.get("/mock/orders")
async def mock_orders():
    await asyncio.sleep(3)
    return {"orders": [1, 2, 3]}




    
#this function runs multiple API calls concurrently
async def fetch_all_data():
    urls = {
        # "users": "https://jsonplaceholder.typicode.com/users",
        # "posts": "https://jsonplaceholder.typicode.com/posts",
        # "todos": "https://jsonplaceholder.typicode.com/todos"
        "users": "http://127.0.0.1:8000/mock/users",
        "orders": "http://127.0.0.1:8000/mock/orders"
    }

    tasks = [fetch_api(url) for url in urls.values()]

    #runs all tasks concurrently
    results = await asyncio.gather(*tasks)

    # Map results back to keys
    return {
        # "users": results[0],
        # "posts": results[1],
        # "todos": results[2]
        "users" : results[0],
        "orders" : results[1]
    }

