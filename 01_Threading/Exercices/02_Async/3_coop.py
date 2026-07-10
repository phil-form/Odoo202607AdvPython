import asyncio
import time

tics = 0

async def beat():
    global tics

    try:
        while True:
            await asyncio.sleep(0.2)
            tics += 1
            print("tic")
    except asyncio.CancelledError:
        raise

async def heavy_task(coop: bool):
    for i in range(1, 1001):
        sum(range(100_000))
        if i % 100 == 0:
            print(f"time : {i}")
        elif coop and i % 10 == 0:
            await asyncio.sleep(0)

async def main():
    global tics
    for coop in (False, True):
        print("Coop" if coop else "No-Coop")
        b = asyncio.create_task(beat())
        start = time.perf_counter()

        await heavy_task(coop)
        print(f"time : {time.perf_counter() - start:.2f}s, tics : {tics}")
        b.cancel()
        await asyncio.gather(b, return_exceptions=True)

asyncio.run(main())