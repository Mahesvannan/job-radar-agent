from app.schemas.profile import CandidateProfile
from app.schemas.search import RankedJobUrl
from app.services.source_selector import default_sources
from app.services.search_query_builder import build_search_queries
from app.services.url_ranker import rank_result
from app.services.brightdata_client import BrightDataClient


class SearchAgent:
    def __init__(self, brightdata_client: BrightDataClient):
        self.brightdata_client = brightdata_client

    async def run(self, profile: CandidateProfile, max_queries: int = 20) -> list[RankedJobUrl]:
        sources = default_sources()
        queries = build_search_queries(profile, sources)

        # Keep v1 manageable
        selected_queries = queries[:max_queries]

        all_ranked: list[RankedJobUrl] = []

        for q in selected_queries:
            results = await self.brightdata_client.search(q.query, q.source)
            for result in results:
                ranked = rank_result(result, profile)
                all_ranked.append(ranked)

        return self._dedupe_and_sort(all_ranked)

    def _dedupe_and_sort(self, items: list[RankedJobUrl]) -> list[RankedJobUrl]:
        best_by_url = {}

        for item in items:
            existing = best_by_url.get(item.url)
            if not existing or item.score > existing.score:
                best_by_url[item.url] = item

        return sorted(best_by_url.values(), key=lambda x: x.score, reverse=True)