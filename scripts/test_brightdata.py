import asyncio

from app.services.brightdata_client import BrightDataClient


async def main():

    client = BrightDataClient()

    results = await client.search(
        "Senior Java Backend Engineer Berlin",
        "google"
    )


    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())