import asyncio
import random

async def mission(n):
    try:
        print(f" Mission {n} Start !")
        await asyncio.sleep(random.uniform(0.1, 0.3))
        if n % 3 == 0:
            raise ValueError(f"Mission {n} Error")
        print(f" Mission {n} done !")
        return n * 10
    except asyncio.CancelledError:
        print(f" Mission {n} Cancelled !")
        raise

async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(mission(n)) for n in range(1, 10)]
    except* ValueError as grp:
        print(f"Total Exceptions : {len(grp.exceptions)} : ")
        for e in grp.exceptions:
            print(f"\t - {e}")

asyncio.run(main())