import asyncio

download_task_event = asyncio.Event()
process_task_event = asyncio.Event()
data = []

async def download_task():
    global data
    count = 0
    for i in range(10):
        await download_task_event.wait()
        download_task_event.clear()
        print("Downloading running")
        await asyncio.sleep(2)
        data.append(f"data {count}")
        count += 1
        process_task_event.set()

async def process_task():
    for i in range(10):
        await process_task_event.wait()
        process_task_event.clear()
        current = data[-1]
        print(f"Processing running {current}")
        await asyncio.sleep(2)
        download_task_event.set()

async def main():
    download_task_event.set()
    await asyncio.gather(process_task(), download_task())

asyncio.run(main())