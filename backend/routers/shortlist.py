from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Candidate

router = APIRouter(
    prefix="/shortlist",
    tags=["Shortlist"]
)

@router.post("/generate")
def generate_shortlist(db: Session = Depends(get_db)):
    try:
        candidates = db.query(Candidate).all()

        count = 0

        for candidate in candidates:

            if (candidate.final_score or 0) >= 45:
                candidate.shortlisted = "Yes"
                count += 1
            else:
                candidate.shortlisted = "No"

        db.commit()

        return {
            "message": f"{count} candidates shortlisted"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))