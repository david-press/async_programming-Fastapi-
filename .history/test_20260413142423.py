import asyncio # this enables ascync concurreny handling

async def fetch_weather():
    await asyncio.sleep(2) #this simulate network delays
    return {"weather":"Sunny"}

async def fetch_news():
    await asyncio.sleep(3)
    return {"news":"its good in us"}

async def fetch_market():
    await asyncio.sleep(1)
    return {"market":"bullish"}

async def get_dashboard():
    results = await asyncio.gather( #all task are schedul
        ed immediately,event loop manages switching and no function blocks other
        fetch_weather(),
        fetch_news(),
        fetch_market()
    )
    combined = {}
    for r in results:
        combined.update(r)

    return combined

#total time = longest task(not sum)
result = asyncio.run(get_dashboard()) #the .run creates an event loop,schedules routine and runs until completion
print(result)