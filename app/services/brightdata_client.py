import os
import httpx

from dotenv import load_dotenv

from app.schemas.search import SearchResultItem


load_dotenv()


class BrightDataClient:

    def __init__(self):
        self.api_key = os.getenv("BRIGHTDATA_API_KEY")

        if not self.api_key:
            raise ValueError(
                "BRIGHTDATA_API_KEY is missing"
            )

        self.base_url = (
            "https://api.brightdata.com"
        )


    async def search(
        self,
        query: str,
        source: str
    ) -> list[SearchResultItem]:

        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }


        payload = {
            "query": query
        }


        async with httpx.AsyncClient() as client:

            response = await client.post(
                self.base_url,
                headers=headers,
                json=payload,
                timeout=30
            )


        response.raise_for_status()

        data = response.json()


        return self._normalize_results(
            query,
            source,
            data
        )


    def _normalize_results(
        self,
        query: str,
        source: str,
        data: dict
    ):

        results = []

        for item in data.get("results", []):

            results.append(
                SearchResultItem(
                    query=query,
                    source=source,
                    url=item.get("url"),
                    title=item.get("title"),
                    snippet=item.get("snippet")
                )
            )

        return results