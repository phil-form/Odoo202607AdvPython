import time
import random

import asyncio

en_cours = 0
sem = asyncio.Semaphore(3)


async def request(i: int):
    global en_cours
    async with sem:
        en_cours += 1
        print(f"Requests in progress {en_cours}")
        await asyncio.sleep(random.uniform(0.2, 2))
        en_cours -= 1


async def demo_semaphores():
    start = time.perf_counter()
    await asyncio.gather(*(request(i) for i in range(1, 10)))
    print(f"Jamais plus de 3 requêtes en même temps")

asyncio.run(demo_semaphores())