from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
import pandas as pd

from backend.database import get_db
from backend.models import Candidate

router = APIRouter(
    prefix="/test-results",
    tags=["Test Results"]
)
@router.post("/upload")
async def upload_test_results(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    df = pd.read_csv(file.file)

    updated = 0

    for _, row in df.iterrows():

        candidate = (
            db.query(Candidate)
            .filter(Candidate.email == row["Email"])
            .first()
        )

        if candidate:

            candidate.logical_score = row["Logical Aptitude Score"]
            candidate.coding_score = row["Coding Test Score"]

            candidate.final_score = (
                candidate.resume_score * 0.4 +
                candidate.github_score * 0.2 +
                candidate.logical_score * 0.2 +
                candidate.coding_score * 0.2
            )

            updated += 1

    db.commit()

    return {
        "message": f"{updated} candidates updated successfully"
    }