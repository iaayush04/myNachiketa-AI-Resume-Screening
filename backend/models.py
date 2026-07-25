from sqlalchemy import Column, Integer, String, Float, Text
from backend.database import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=True)
    email = Column(String, nullable=True)

    college = Column(String, nullable=True)
    branch = Column(String, nullable=True)
    cgpa = Column(Float, nullable=True)

    best_ai_project = Column(String, nullable=True)
    research_work = Column(String, nullable=True)

    github = Column(String, nullable=True)
    resume_link = Column(String, nullable=True)

    resume_path = Column(String, nullable=True)
    resume_text = Column(String, nullable=True)
    skills = Column(String, nullable=True)

    resume_score = Column(Float, default=0)
    github_score = Column(Float, default=0)
    logical_score = Column(Float, default=0)
    coding_score = Column(Float, default=0)
    final_score = Column(Float, default=0)
    shortlisted = Column(String, default="No")


class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=True)
    company = Column(String, nullable=True)

    description = Column(Text, nullable=False)

    required_skills = Column(Text, nullable=True)