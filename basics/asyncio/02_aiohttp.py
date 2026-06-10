import asyncio
import aiohttp
import time

async def fetch_url(session, url):
    # print(f"Trying to fetch {url}")
    # async with session.get(url) as response:
    #     print(f"The {url} is fetched as response code is {response.status}")

    print(f"{time.strftime('%X')} → Trying {url}")
    async with session.get(url) as response:
        print(f"{time.strftime('%X')} → Done {url} ({response.status})")


async def main():
    urls = ["https://httpbin.org/delay/3", "https://httpbin.org/delay/2", "https://httpbin.org/delay/1"]
    async with aiohttp.ClientSession() as session:
        task = [fetch_url(session, url) for url in urls]
        await asyncio.gather(*task)

asyncio.run(main())