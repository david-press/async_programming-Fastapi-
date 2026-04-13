import httpx #no need  for requests
import asyncio


async def fetch_api(url:str):
    """
    
    """"
    async with httpx.AsyncClient() as client:
        response = await client.get(url) #non blocking
        return response.json()
    
