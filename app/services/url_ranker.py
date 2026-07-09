from urllib.parse import urlparse
from app.schemas.profile import CandidateProfile
from app.schemas.search import SearchResultItem, RankedJobUrl


GOOD_JOB_PATH_HINTS = [
    "/jobs/",
    "/job/",
    "lever.co",
    "greenhouse.io",
    "linkedin.com/jobs",
    "workdayjobs.com"
]

BAD_HINTS = [
    "/company/",
    "/about/",
    "/blog/",
    "/people/"
]


def rank_result(
    item: SearchResultItem,
    profile: CandidateProfile
) -> RankedJobUrl:
    score = 0.0
    reasons = []

    text = f"{item.title or ''} {item.snippet or ''}".lower()
    url = item.url.lower()

    # 1) URL pattern score
    if any(hint in url for hint in GOOD_JOB_PATH_HINTS):
        score += 30
        reasons.append("Looks like a direct job posting URL")

    if any(bad in url for bad in BAD_HINTS):
        score -= 20
        reasons.append("Looks like a non-job page")

    # 2) role match score
    for role in profile.target_roles:
        if role.lower() in text:
            score += 20
            reasons.append(f"Role match: {role}")

    # 3) skill match score
    for skill in profile.skills[:5]:
        if skill.lower() in text:
            score += 8
            reasons.append(f"Skill match: {skill}")

    # 4) location match
    for loc in profile.locations:
        if loc.lower() in text:
            score += 10
            reasons.append(f"Location match: {loc}")

    # 5) basic company hint extraction
    company_hint = extract_company_hint(item.url, item.title)

    return RankedJobUrl(
        query=item.query,
        source=item.source,
        url=item.url,
        title_hint=item.title,
        company_hint=company_hint,
        score=score,
        reasons=reasons
    )


def extract_company_hint(url: str, title: str | None) -> str | None:
    if "lever.co" in url:
        parts = url.split("/")
        if len(parts) > 3:
            return parts[3]
    if title and " at " in title:
        return title.split(" at ")[-1].strip()
    return None