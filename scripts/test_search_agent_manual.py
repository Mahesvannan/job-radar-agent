import asyncio

from app.schemas.profile import CandidateProfile
from app.agents.search_agent import SearchAgent
from app.services.brightdata_client import BrightDataClient


async def main():

    profile = CandidateProfile(
        target_roles=[
            "Senior Backend Engineer",
            "Platform Engineer",
            "AI Engineer"
        ],
        skills=[
            "Java",
            "Spring Boot",
            "Microservices",
            "Kafka"
        ],
        nice_to_have_skills=[
            "Kubernetes",
            "AWS",
            "LLM"
        ],
        locations=[
            "Berlin",
            "Germany",
            "Remote Germany"
        ],
        experience_years=10
    )


    agent = SearchAgent(
        BrightDataClient()
    )


    results = await agent.run(
        profile,
        max_queries=10
    )


    print("\n===== SEARCH RESULTS =====\n")


    for index, job in enumerate(results, start=1):

        print(f"{index}. {job.title_hint}")
        print(f"URL: {job.url}")
        print(f"Source: {job.source}")
        print(f"Score: {job.score}")
        print("Reasons:")

        for reason in job.reasons:
            print(f"  - {reason}")

        print("-" * 80)



if __name__ == "__main__":
    asyncio.run(main())