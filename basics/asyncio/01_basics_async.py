import asyncio

async def count(i):
    print(f"The function has started counting: {i}")
    await asyncio.sleep(3)
    print(f"the function has stopped sleeping {i}")

async def main():
    task = [count(i) for i in range(4)]
    await asyncio.gather(*task)

asyncio.run(main())