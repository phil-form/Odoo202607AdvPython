import asyncio
import time

from _testcapi import awaitType


def disk_inventory(name):
    time.sleep(1.0)
    return f"{name} : 42 fichiers"

tics = 0

async def beat():
    global tics
    while True:
        await asyncio.sleep(0.1)
        tics += 1

async def frozen():
    return [disk_inventory(f"vol:{n}") for n in range(5)]

async def to_thread():
    return await asyncio.gather(
        *(asyncio.to_thread(disk_inventory, f"vol:{n}") for n in range(5))
    )

async def main():
    global tics
    tics = 0
    b = asyncio.create_task(beat())
    start = time.perf_counter()
    results = await frozen()
    total_time = time.perf_counter() - start

    b.cancel()
    await asyncio.gather(b, return_exceptions=True)
    print(f"Frozen : time -> {total_time:.2f}s ticks -> {tics}, {len(results)} volumes")

    tics = 0
    b = asyncio.create_task(beat())
    start = time.perf_counter()
    results = await to_thread()
    total_time = time.perf_counter() - start

    b.cancel()
    await asyncio.gather(b, return_exceptions=True)
    print(f"To Thread : time -> {total_time:.2f}s ticks -> {tics}, {len(results)} volumes")

asyncio.run(main())