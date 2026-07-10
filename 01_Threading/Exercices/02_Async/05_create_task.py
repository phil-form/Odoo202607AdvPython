import asyncio
import time

async def lourde():
    print("Start lourde")
    await asyncio.sleep(3)
    print("Lourde ok")

async def legere():
    print("Start legere")
    await asyncio.sleep(0.3)
    print("Légère ok")

async def version_a():
    await lourde()
    for i in range(5):
        await legere()


async def version_b():
    task = asyncio.create_task(lourde())
    for i in range(5):
        await legere()

    await task

async def main():
    print("\nStart Version A")
    start = time.perf_counter()
    await version_a()
    print(f"Version A : {time.perf_counter() - start:.2f}s")

    print("\nStart Version B")
    start = time.perf_counter()
    await version_b()
    print(f"Version B : {time.perf_counter() - start:.2f}s")

asyncio.run(main())