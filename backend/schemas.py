from pydantic import BaseModel


class CandidateResponse(BaseModel):
    id: int
    name: str | None = None
    email: str | None = None
    github: str | None = None
    skills: str | None = None
    resume_path: str | None = None

    github_score: float = 0
    resume_score: float = 0
    final_score: float = 0

    class Config:
        from_attributes = True


class JobDescriptionResponse(BaseModel):
    id: int
    title: str | None = None
    company: str | None = None
    description: str
    required_skills: str | None = None

    class Config:
        from_attributes = True
