import httpx #no need  for requests
import asyncio


async def fetch_api(url:str):
    """
    -to make async HTTP request
    - return JSON request
    -async is 

    """
    async with httpx.AsyncClient() as client:
        response = await client.get(url) #non blocking
        return response.json()
    
