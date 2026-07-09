from app.schemas.search import SearchSource


def default_sources() -> list[SearchSource]:
    return [
        SearchSource(
            name="lever",
            domain_patterns=["jobs.lever.co"]
        ),
        SearchSource(
            name="greenhouse",
            domain_patterns=["boards.greenhouse.io", "job-boards.greenhouse.io"]
        ),
        SearchSource(
            name="linkedin",
            domain_patterns=["linkedin.com/jobs"]
        ),
        SearchSource(
            name="company_careers",
            domain_patterns=["careers", "jobs", "workdayjobs"]
        ),
    ]