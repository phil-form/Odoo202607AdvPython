import asyncio
import time

tics = 0

def blocking_task(name, delay):
    time.sleep(delay)
    return name

async def beat():
    global tics

    try:
        while True:
            await asyncio.sleep(0.2)
            tics += 1
            print("tic")
    except asyncio.CancelledError:
        raise

async def main():
    global tics

    b = asyncio.create_task(beat())
    start = time.perf_counter()
    res = await asyncio.gather(
        asyncio.to_thread(blocking_task, "test", 10)
    )
    print(f"time : {time.perf_counter() - start:.2f}s, tics : {tics}")
    b.cancel()
    await asyncio.gather(b, return_exceptions=True)


asyncio.run(main())