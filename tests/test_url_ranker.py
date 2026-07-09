from app.schemas.profile import CandidateProfile
from app.schemas.search import SearchResultItem
from app.services.url_ranker import rank_result


def test_rank_result():
    profile = CandidateProfile(
        target_roles=["Senior Backend Engineer"],
        skills=["Java", "Spring Boot"],
        nice_to_have_skills=[],
        locations=["Berlin"],
        experience_years=10
    )

    item = SearchResultItem(
        query="Senior Backend Engineer Berlin site:jobs.lever.co",
        source="lever",
        url="https://jobs.lever.co/acme/123",
        title="Senior Backend Engineer at Acme",
        snippet="Java Spring Boot Berlin"
    )

    ranked = rank_result(item, profile)

    assert ranked.score > 0
    assert ranked.company_hint is not None