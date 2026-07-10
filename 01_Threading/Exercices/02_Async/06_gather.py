import asyncio
import random

async def mission(n):
    await asyncio.sleep(random.uniform(0.1, 0.3))

    if n % 3 == 0:
        raise ValueError(f"mission {n}")

    print(f"mission {n} : {n * 10}")

async def main():
    print("Sans le return_exception")
    try:
        await asyncio.gather(*(mission(n) for n in range(1, 10)))
    except ValueError as e:
        print(f"gather a levé : {e}")

    await asyncio.sleep(0.5)

    print("Avec return_exception")

    results = await asyncio.gather(*(mission(n) for n in range(1, 10)), return_exceptions=True)

    success = [r for r in results if not isinstance(r, Exception)]
    fail = [r for r in results if isinstance(r, Exception)]

    print(f"Success : {len(success)} Failure : {len(fail)}")

asyncio.run(main())