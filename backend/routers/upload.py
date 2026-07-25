from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models import Candidate

from backend.services.pdf_parser import extract_text_from_pdf
from backend.services.resume_extractor import extract_resume_details
from backend.services.skills_extractor import extract_skills

import shutil
import os

router = APIRouter(tags=["Candidate Upload"])

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload/candidates")
async def upload_candidates(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract Resume Text
    resume_text = extract_text_from_pdf(file_path)

    # Extract Basic Details
    details = extract_resume_details(resume_text)

    # Extract Skills
    skills = extract_skills(resume_text)

    print("Detected Skills:", skills)

    # Save Candidate
    candidate = Candidate(
        name=details["name"],
        email=details["email"],
        github=details["github"],
        skills=",".join(skills),
        resume_path=file_path,
        resume_text=resume_text
    )

    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    return {
        "status": "success",
        "candidate_id": candidate.id,
        "filename": file.filename,
        "saved_at": file_path,
        "skills": skills
    }
