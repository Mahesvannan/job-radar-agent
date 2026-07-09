from pydantic import BaseModel, Field
from typing import List, Optional


class SearchSource(BaseModel):
    name: str
    domain_patterns: List[str]
    enabled: bool = True


class SearchQuery(BaseModel):
    source: str
    query: str
    priority: int = 1


class SearchResultItem(BaseModel):
    query: str
    source: str
    url: str
    title: Optional[str] = None
    snippet: Optional[str] = None


class RankedJobUrl(BaseModel):
    query: str
    source: str
    url: str
    title_hint: Optional[str] = None
    company_hint: Optional[str] = None
    score: float = 0.0
    reasons: List[str] = Field(default_factory=list)