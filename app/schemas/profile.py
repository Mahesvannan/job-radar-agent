from pydantic import BaseModel, Field
from typing import List


class CandidateProfile(BaseModel):
    target_roles: List[str]
    skills: List[str]
    nice_to_have_skills: List[str] = Field(default_factory=list)
    locations: List[str]
    experience_years: int