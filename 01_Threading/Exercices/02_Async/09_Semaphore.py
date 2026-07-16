import asyncio
import random
import time

sem = asyncio.Semaphore(3)
current = 0
max_reach = 0

async def request(i):
    global current, max_reach

    async with sem:
        current += 1
        max_reach = max(max_reach, current)
        assert current <= 3, "Maximum reached !"
        resp_time = random.uniform(0.1, 1)
        await asyncio.sleep(resp_time)
        print(f"request {i} : {resp_time}s")
        current -= 1

async def main():
    start = time.perf_counter()
    await asyncio.gather(
        *(request(i) for i in range(12))
    )

    print(f"Time : {time.perf_counter() - start:.2f}s, max {max_reach}")
    assert max_reach == 3

asyncio.run(main())