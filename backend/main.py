from backend.routers.shortlist import router as shortlist_router
from backend.routers.test_results import router as test_results_router
from backend.routers.email import router as email_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers.csv_upload import router as csv_router
from backend.routers.upload import router as upload_router
from backend.routers.candidates import router as candidate_router
from backend.routers.job_description import router as job_router
from backend.database import engine, Base
from backend.routers.matching import router as matching_router
from backend.routers.ranking import router as ranking_router
from backend.routers.github import router as github_router
import backend.models
app = FastAPI(
    
    title="myNachiketa AI Candidate Screening Platform",
    description="AI-powered recruitment automation system",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)

app.include_router(upload_router)
app.include_router(candidate_router)
app.include_router(csv_router)
app.include_router(job_router)
app.include_router(matching_router)
app.include_router(ranking_router)
app.include_router(github_router)
app.include_router(email_router)
app.include_router(test_results_router)
app.include_router(shortlist_router)
@app.get("/")
def root():
    return {
        "status": "success",
        "message": "Backend is running 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }