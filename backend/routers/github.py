from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Candidate
from backend.services.github_analyzer import analyze_github
from backend.services.github_score import calculate_github_score

router = APIRouter(
    prefix="/github",
    tags=["GitHub Analysis"]
)


@router.get("/analyze/{candidate_id}")
def analyze_candidate_github(
    candidate_id: int,
    db: Session = Depends(get_db)
):
   
    candidate = (
        db.query(Candidate)
        .filter(Candidate.id == candidate_id)
        .first()
    )

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    if not candidate.github:
        raise HTTPException(
            status_code=400,
            detail="GitHub profile not found"
        )

    
    github_username = candidate.github.rstrip("/").split("/")[-1]

    result = analyze_github(github_username)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="GitHub user not found"
        )

    # GitHub Score Calculate
    score_result = calculate_github_score(result)

    # Database Update
    candidate.github_score = score_result["github_score"]

    db.commit()
    db.refresh(candidate)

    return {
        **result,
        **score_result
    }