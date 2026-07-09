import os
import httpx

from dotenv import load_dotenv

load_dotenv()


class BrightDataUnlockerClient:

    def __init__(self):

        self.api_key = os.getenv(
            "BRIGHTDATA_API_KEY"
        )

        self.zone = os.getenv(
            "BRIGHTDATA_UNLOCKER_ZONE"
        )

        if not self.api_key:
            raise ValueError(
                "Missing BRIGHTDATA_API_KEY"
            )

        if not self.zone:
            raise ValueError(
                "Missing BRIGHTDATA_UNLOCKER_ZONE"
            )

        self.endpoint = (
            "https://api.brightdata.com/request"
        )


    async def fetch_page(
        self,
        target_url: str
    ) -> str:

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "zone": self.zone,
            "url": target_url,
            "format": "raw"
        }

        async with httpx.AsyncClient() as client:

            response = await client.post(
                self.endpoint,
                headers=headers,
                json=payload,
                timeout=60
            )

        print("\n===== BRIGHT DATA DEBUG =====")
        print("Target URL:", target_url)
        print("HTTP status:", response.status_code)
        print(
            "Content-Type:",
            response.headers.get("content-type")
        )
        print(
            "Content-Length header:",
            response.headers.get("content-length")
        )
        print(
            "Raw bytes length:",
            len(response.content)
        )
        print(
            "Text length:",
            len(response.text)
        )
        print(
            "First 300 raw bytes:",
            response.content[:300]
        )
        print("===== END DEBUG =====\n")

        response.raise_for_status()

        return response.text