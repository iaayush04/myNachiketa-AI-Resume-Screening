from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from email.message import EmailMessage
import smtplib

from backend.database import get_db
from backend.models import Candidate

router = APIRouter(
    prefix="/email",
    tags=["Email"]
)

# Replace these with your Gmail and App Password
EMAIL_ADDRESS = "ayushkatheriya2022@gmail.com"
EMAIL_PASSWORD = "qymb lium jhkq ldcj"


@router.post("/send-test/{candidate_id}")
def send_test_link(
    candidate_id: int,
    db: Session = Depends(get_db)
):

    candidate = db.query(Candidate).filter(
        Candidate.id == candidate_id
    ).first()

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    msg = EmailMessage()

    msg["Subject"] = "AI Screening Test Invitation"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = candidate.email

    msg.set_content(
        f"""
Hello {candidate.name},

Congratulations!

You have been shortlisted for the next round.

Please complete your assessment using the link below:

https://your-test-link.com

Best of luck!

Regards,
myNachiketa Recruitment Team
"""
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        return {
            "status": "success",
            "message": f"Test link sent to {candidate.email}"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )