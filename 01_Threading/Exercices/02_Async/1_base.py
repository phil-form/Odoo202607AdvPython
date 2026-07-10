import asyncio
import time

async def task(name, delay):
    await asyncio.sleep(delay)
    return name

# Predict : ~6s
async def case1():
    await task("a", 1)
    await task("b", 2)
    await task("c", 3)

# Predict : ~3s
async def case2():
    await asyncio.gather(task("a", 1), task("b", 2), task("c", 3))

# Predict : ~3s
async def case3():
    await asyncio.gather(task("a", 1), task("b", 1), task("c", 1))
    await task("d", 2)

async def main():
    for name, task, predict in [
        ("case1", case1, 6),
        ("case2", case2, 3),
        ("case3", case3, 3),
    ]:
        start = time.perf_counter()
        await task()
        print(f"{name} predict : {predict} result : {time.perf_counter() - start:.2f}s")

asyncio.run(main())