from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Candidate

from backend.services.resume_downloader import download_resume
from backend.services.resume_parser import extract_resume_text

import pandas as pd
import shutil
import os

router = APIRouter(tags=["CSV Upload"])

UPLOAD_FOLDER = "uploads/csv"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload/csv")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    # Save uploaded CSV
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Read CSV
    df = pd.read_csv(file_path)

    # Process each candidate
    for _, row in df.iterrows():

        # Download resume
        resume_path = download_resume(row["Resume Link"])

        # Extract resume text
        resume_text = extract_resume_text(resume_path)

        candidate = Candidate(
            name=row["Name"],
            email=row["Email"],

            college=row["College"],
            branch=row["Branch"],
            cgpa=row["CGPA"],

            best_ai_project=row["Best AI Project"],
            research_work=row["Research Work"],

            github=row["GitHub Profile"],
            resume_link=row["Resume Link"],

            resume_path=resume_path,
            resume_text=resume_text,
        )

        db.add(candidate)

    db.commit()

    print("Committed successfully!")

    all_candidates = db.query(Candidate).all()

    print("Total candidates after commit:", len(all_candidates))

    for c in all_candidates:
        print(c.id, c.name)

    return {
        "status": "success",
        "message": "CSV uploaded and resumes processed successfully.",
        "total_candidates": len(df)
    }