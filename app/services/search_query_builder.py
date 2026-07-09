from itertools import product
from app.schemas.profile import CandidateProfile
from app.schemas.search import SearchQuery, SearchSource


ROLE_KEYWORDS = {
    "Senior Backend Engineer": [
        "Senior Backend Engineer",
        "Senior Software Engineer Backend",
        "Java Backend Engineer"
    ],
    "Senior Software Engineer": [
        "Senior Software Engineer",
        "Senior Software Developer"
    ],
    "Platform Engineer": [
        "Platform Engineer",
        "Backend Platform Engineer"
    ],
    "AI Engineer": [
        "AI Engineer",
        "LLM Engineer",
        "Applied AI Engineer"
    ]
}


def build_search_queries(
    profile: CandidateProfile,
    sources: list[SearchSource]
) -> list[SearchQuery]:
    queries: list[SearchQuery] = []

    top_skill = profile.skills[0] if profile.skills else None
    second_skill = profile.skills[1] if len(profile.skills) > 1 else None

    for role in profile.target_roles:
        role_variants = ROLE_KEYWORDS.get(role, [role])

        for role_variant in role_variants:
            for location in profile.locations:
                for source in sources:
                    domain_part = ""
                    if source.name == "lever":
                        domain_part = "site:jobs.lever.co"
                    elif source.name == "greenhouse":
                        domain_part = "site:boards.greenhouse.io OR site:job-boards.greenhouse.io"
                    elif source.name == "linkedin":
                        domain_part = "site:linkedin.com/jobs"
                    elif source.name == "company_careers":
                        domain_part = "careers jobs"

                    # query 1: role + location
                    queries.append(SearchQuery(
                        source=source.name,
                        query=f'{role_variant} {location} {domain_part}',
                        priority=1
                    ))

                    # query 2: role + primary skill + location
                    if top_skill:
                        queries.append(SearchQuery(
                            source=source.name,
                            query=f'{top_skill} {role_variant} {location} {domain_part}',
                            priority=2
                        ))

                    # query 3: role + two skills + location
                    if top_skill and second_skill:
                        queries.append(SearchQuery(
                            source=source.name,
                            query=f'{top_skill} {second_skill} {role_variant} {location} {domain_part}',
                            priority=3
                        ))

    return dedupe_queries(queries)


def dedupe_queries(queries: list[SearchQuery]) -> list[SearchQuery]:
    seen = set()
    deduped = []

    for q in queries:
        key = (q.source, q.query.lower().strip())
        if key not in seen:
            seen.add(key)
            deduped.append(q)

    return deduped