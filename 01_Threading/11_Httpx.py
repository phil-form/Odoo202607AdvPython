import asyncio
import httpx


async def get_data(client: httpx.AsyncClient, url):
    response = await client.get(url)
    response.raise_for_status()
    return response

async def main():
    urls = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/status/404",
        "https://httpbin.org/status/500",
        "https://httpbin.org/status/200",
    ]

    async with httpx.AsyncClient() as client:
        tasks = [get_data(client, u) for u in urls]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        for index, res in enumerate(results):
            if isinstance(res, Exception):
                print(f"Error on url {index} : {type(res)} {res}")
            else:
                print(f"Success {index} : {res}")

asyncio.run(main())