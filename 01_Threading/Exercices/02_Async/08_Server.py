import asyncio
import random
from collections import Counter



async def server(n):
    await asyncio.sleep(random.uniform(0.05, 1))
    return f"response {n}"

async def server_call(n, max_try=4):
    for try_call in range(1, max_try + 1):
        try:
            async with asyncio.timeout(0.15):
                response = await server(try_call)
            return f"call {n} : {response}"
        except:
            if try_call == max_try:
                raise
            await asyncio.sleep(0.05 * 2 ** try_call)

async def main():
    results = await asyncio.gather(
        *(server_call(n) for n in range(20)), return_exceptions=True
    )

    stats = Counter("failed " if isinstance(r, Exception) else f"response : {r}" for r in results)

    for key in sorted(stats):
        print(f"{key} : {stats[key]}")

asyncio.run(main())

