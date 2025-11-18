from typing import List, Optional
from pydantic import BaseModel


class FileInfo(BaseModel):
    filename: str
    mimetype: Optinonal[str] = None
    size_bytes: Optional[int] = None
    pages: Optional[int] = None
    language: Optional[str] = None


class SummaryInfo(BaseModel):
    headline: str
    short_bio: Optional[str] = None


class ScoreInfo(BaseModel):
    overall: int
    structure: Optional[int] = None
    skills: Optional[int] = None
    experience: Optional[int] = None
    readability: Optional[int] = None


class SectionInfo(BaseModel):
    has_header: bool
    has_contact: bool
    has_summary: bool
    has_education: bool
    has_experience: bool
    has_projects: bool
    has_projects: bool
    has_skills: bool
    has_certifications: bool


class SkillItem(BaseModel):
    name: str
    confidence: Optional[float] = None


class SkillInfo(BaseModel):
    technical: List[SkillItem]
    confidence: Optional[float] = None


class ExperienceItem(BaseModel):
    title: Optional[str] = None
    organization: Optional[str] = None
    duration_text: Optional[str] = None
    duration_months_est: Optional[int] = None
    highlights: List[str] = []


class ExperienceInfo(BaseModel):
    total_entries: int
    items: List[ExperienceItem]


class EducationItem(BaseModel):
    degree: Optional[str] = None
    institution: Optional[str] = None
    gpa: Optional[float] = None
    gpa_scale: Optional[float] = None
    year_start: Optional[int] = None
    year_end: Optional[int] = None


class EducationInfo(BaseModel):
    highest_degree: Optional[str] = None
    items: List[EducationItem]


class IssueItem(BaseModel):
    code: str
    severity: str
    message: str
    hint: Optional[str] = None


class FeedbackInfo(BaseModel):
    strengths: List[str]
    weakness: List[str]
    suggestions: List[str]


class MetaInfo(BaseModel):
    processing_time_ms: Optional[int] = None
    model: Optional[str] = None
    debug: bool = False


class AnalysisResponse(BaseModel):
    status: str
    version: str
    analysis_id: str
    file: FileInfo
    summary: SummaryInfo
    score: ScoreInfo
    section: SectionInfo
    skills: SkillInfo
    experience: ExperienceInfo
    education: EducationInfo
    issues: List[IssueItem]
    feedback: FeedbackInfo
    meta: MetaInfo


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: Optional[str] = None


class ErrorResponse(BaseModel):
    status: str
    error: ErrorDetail
