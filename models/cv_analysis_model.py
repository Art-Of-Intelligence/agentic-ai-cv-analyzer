from __future__ import annotations

from enum import Enum
from typing import List, Optional, Literal
from pydantic import BaseModel, Field, conint, confloat


# -----------------------------
# Enums
# -----------------------------
class Status(str, Enum):
    ok = "ok"
    needs_more_info = "needs_more_info"
    no_change_detected = "no_change_detected"


class Seniority(str, Enum):
    intern = "intern"
    junior = "junior"
    mid = "mid"
    senior = "senior"
    lead = "lead"
    unknown = "unknown"


class MarketAlignment(str, Enum):
    below = "below"
    aligned = "aligned"
    above = "above"


# -----------------------------
# Models
# -----------------------------
class CandidateProfile(BaseModel):
    seniority: Seniority = Field(..., description="Estimated seniority level from CV evidence.")
    estimated_years_experience: confloat(ge=0, le=60) = Field(
        ...,
        description="Estimated total years of professional experience."
    )
    target_roles: List[str] = Field(default_factory=list, description="Likely target roles/titles.")


class Skills(BaseModel):
    languages: List[str] = Field(default_factory=list)
    frameworks: List[str] = Field(default_factory=list)
    databases: List[str] = Field(default_factory=list)
    cloud_devops: List[str] = Field(default_factory=list)
    tools: List[str] = Field(default_factory=list)


class ExperienceSummary(BaseModel):
    roles_count: conint(ge=0, le=100) = Field(..., description="Number of roles detected.")
    key_achievements: List[str] = Field(default_factory=list, description="Top achievements extracted from CV.")
    impact_score: confloat(ge=0, le=10) = Field(..., description="Overall impact score (0-10).")


class CVQuality(BaseModel):
    overall_score: conint(ge=0, le=100) = Field(..., description="Overall CV quality score (0-100).")
    major_issues: List[str] = Field(default_factory=list, description="Major CV problems impacting hiring chances.")


class SalaryRange(BaseModel):
    min: Optional[confloat(ge=0)] = Field(None, description="Minimum estimated salary (market estimate).")
    max: Optional[confloat(ge=0)] = Field(None, description="Maximum estimated salary (market estimate).")


class SalaryInsights(BaseModel):
    currency: str = Field("", description="ISO-like currency code if known (e.g., USD, LKR).")
    estimated_salary_range: SalaryRange = Field(default_factory=SalaryRange)


class SalaryGapAnalysis(BaseModel):
    expected_salary: Optional[confloat(ge=0)] = Field(None, description="Candidate expected salary if provided.")
    market_alignment: MarketAlignment = Field(
        ...,
        description="Whether expected salary is below/aligned/above market estimate."
    )
    reason: str = Field("", description="Short reason for the alignment result.")


class CVAnalysisResponse(BaseModel):
    status: Status = Field(Status.ok)
    candidate_profile: CandidateProfile
    skills: Skills
    experience_summary: ExperienceSummary
    cv_quality: CVQuality
    salary_insights: SalaryInsights
    salary_gap_analysis: SalaryGapAnalysis
    improvement_suggestions: List[str] = Field(
        default_factory=list,
        description="Up to 5 high-impact, practical improvement suggestions."
    )


# -----------------------------
# Optional: input schema (what your agent receives)
# -----------------------------
class CVAnalysisRequest(BaseModel):
    cv_text: Optional[str] = Field(None, description="Raw CV text.")
    cv_parsed: Optional[dict] = Field(None, description="Parsed CV JSON if available.")
    expected_salary: Optional[confloat(ge=0)] = None
    minimum_salary: Optional[confloat(ge=0)] = None
    currency: Optional[str] = None
    location: Optional[str] = None
    target_roles: List[str] = Field(default_factory=list)
    work_model: Optional[Literal["remote", "hybrid", "onsite"]] = None