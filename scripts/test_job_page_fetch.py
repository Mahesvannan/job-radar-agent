import asyncio

from app.services.brightdata_unlocker_client import BrightDataUnlockerClient


async def test_url(client, url: str):
    print(f"\n\n######## TESTING: {url} ########")
    content = await client.fetch_page(url)
    print("Returned content length:", len(content))
    print("First 500 chars:")
    print(content[:500])


async def main():
    client = BrightDataUnlockerClient()

    urls = [
        "https://geo.brdtest.com/welcome.txt",
        "https://example.com",
        "https://jobs.lever.co",
    ]

    for url in urls:
        await test_url(client, url)


if __name__ == "__main__":
    asyncio.run(main())