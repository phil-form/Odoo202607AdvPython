import asyncio
import time
import urllib.request
import httpx
import dotenv
import os

envs = dotenv.load_dotenv(".env")
print(os.getenv('SERVER_URL'))
BASE = os.getenv('SERVER_URL')

tics = 0

async def beat():
    global tics
    while True:
        await asyncio.sleep(0.1)
        tics += 1

async def blocking_vers():
    for i in range(8):
        with urllib.request.urlopen(f"{BASE}/delay/0.4") as response:
            response.read()

async def httpx_vers():
    async with httpx.AsyncClient() as client:
        responses = await asyncio.gather(
            *(client.get(f"{BASE}/delay/0.4") for _ in range(8))
        )

        assert all(r.status_code == 200 for r in responses)

async def main():
    global tics
    tics = 0
    b = asyncio.create_task(beat())
    start = time.perf_counter()
    await blocking_vers()
    total_time = time.perf_counter() - start

    b.cancel()
    await asyncio.gather(b, return_exceptions=True)
    print(f"Frozen : time -> {total_time:.2f}s ticks -> {tics}")

    tics = 0
    b = asyncio.create_task(beat())
    start = time.perf_counter()
    await httpx_vers()
    total_time = time.perf_counter() - start

    b.cancel()
    await asyncio.gather(b, return_exceptions=True)
    print(f"To Thread : time -> {total_time:.2f}s ticks -> {tics}")


asyncio.run(main())