import asyncio
from app.router.mock_api import mock_users, mock_orders, mock_countries_countries



async def fetch_all_data():

    results = await asyncio.gather(
        mock_users(),
        mock_orders(),
        mock_countriess()
    )

    return {
        "users": results[0],
        "orders": results[1],
        "countries": results[2]
    }