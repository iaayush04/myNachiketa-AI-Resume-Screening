from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.services.scoring_engine import calculate_final_score
from backend.database import get_db
from backend.models import Candidate, JobDescription
from backend.services.matching_engine import match_resume_with_jd

router = APIRouter(
    prefix="/match",
    tags=["Matching"]
)


@router.post("/")
def match_candidate(
    candidate_id: int,
    job_id: int,
    db: Session = Depends(get_db)
):
    
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()

    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

   
    job = db.query(JobDescription).filter(JobDescription.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job Description not found")

   
    resume_skills = candidate.skills.split(",") if candidate.skills else []
    jd_skills = job.required_skills.split(",") if job.required_skills else []

   
    result = match_resume_with_jd(resume_skills, jd_skills)
    
    candidate.resume_score = result["match_percentage"]

    candidate.final_score = calculate_final_score(
    candidate.resume_score,
    candidate.github_score
)

    db.commit()
    db.refresh(candidate)
    return {
    "candidate_id": candidate.id,
    "job_id": job.id,
    "resume_score": candidate.resume_score,
    "final_score": candidate.final_score,
    **result
}