import asyncio

N = 20
sequences = []
ping_event = asyncio.Event()
pong_event = asyncio.Event()

async def ping():
    for i in range(1, N+1):
        await ping_event.wait()
        ping_event.clear()
        print(f"Ping {i}")
        sequences.append("ping")
        pong_event.set()

async def pong():
    for i in range(1, N+1):
        await pong_event.wait()
        pong_event.clear()
        print(f"Pong {i}")
        sequences.append("pong")
        ping_event.set()

async def main():
    ping_event.set()
    await asyncio.gather(ping(), pong())
    assert sequences == ["ping", "pong"] * N, sequences
    print("OK")

asyncio.run(main())