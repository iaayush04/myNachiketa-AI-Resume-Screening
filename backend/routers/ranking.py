from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Candidate

router = APIRouter(
    prefix="/ranked-candidates",
    tags=["Ranking"]
)

@router.get("/")
def get_ranked_candidates(db: Session = Depends(get_db)):
    candidates = (
        db.query(Candidate)
        .order_by(Candidate.final_score.desc())
        .all()
    )

    result = []

    for index, candidate in enumerate(candidates, start=1):
        result.append({
            "rank": index,
            "id": candidate.id,
            "name": candidate.name,
            "email": candidate.email,
            "skills": candidate.skills,
            "github_score": candidate.github_score,
            "resume_score": candidate.resume_score,
            "logical_score": candidate.logical_score,
            "coding_score": candidate.coding_score,
            "final_score": candidate.final_score,
            "shortlisted": candidate.shortlisted
        })

    return result