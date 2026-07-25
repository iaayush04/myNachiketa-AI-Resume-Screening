from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import JobDescription
from backend.services.jd_parser import extract_required_skills

router = APIRouter(
    prefix="/job",
    tags=["Job Description"]
)


@router.post("/upload")
def upload_job_description(
    title: str = Form(...),
    company: str = Form(...),
    description: str = Form(...),
    db: Session = Depends(get_db),
):
    # Extract required skills from Job Description
    skills = extract_required_skills(description)

    # Create Job Description object
    job = JobDescription(
        title=title,
        company=company,
        description=description,
        required_skills=",".join(skills)
    )

    # Save to database
    db.add(job)
    db.commit()
    db.refresh(job)

    return {
        "status": "success",
        "message": "Job Description uploaded successfully.",
        "job_id": job.id,
        "required_skills": skills
    }