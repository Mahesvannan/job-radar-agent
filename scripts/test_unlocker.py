import asyncio

from app.services.brightdata_unlocker_client import (
    BrightDataUnlockerClient
)


async def main():

    client = BrightDataUnlockerClient()


    html = await client.fetch_page(
        "https://geo.brdtest.com/welcome.txt"
    )


    print(html[:1000])


if __name__ == "__main__":
    asyncio.run(main())