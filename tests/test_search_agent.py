import pytest
from app.schemas.profile import CandidateProfile
from app.schemas.search import SearchResultItem
from app.agents.search_agent import SearchAgent


class FakeBrightDataClient:
    async def search(self, query: str, source: str):
        return [
            SearchResultItem(
                query=query,
                source=source,
                url="https://jobs.lever.co/testco/123",
                title="Senior Backend Engineer at TestCo",
                snippet="Java Spring Boot Berlin"
            )
        ]


@pytest.mark.asyncio
async def test_search_agent_run():
    profile = CandidateProfile(
        target_roles=["Senior Backend Engineer"],
        skills=["Java", "Spring Boot"],
        nice_to_have_skills=[],
        locations=["Berlin"],
        experience_years=10
    )

    agent = SearchAgent(FakeBrightDataClient())
    results = await agent.run(profile, max_queries=5)

    assert len(results) > 0
    assert results[0].score > 0