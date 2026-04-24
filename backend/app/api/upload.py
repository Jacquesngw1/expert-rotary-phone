import os
import shutil
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.database import SessionLocal
from app.models import Resume, JobDescription, Match
from app.tasks.worker import process_match
from app.config import settings

router = APIRouter()

@router.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    # Sanitize filename to prevent path traversal attacks
    safe_filename = os.path.basename(file.filename or "upload")
    if not safe_filename:
        raise HTTPException(status_code=400, detail="Invalid filename")
    file_path = os.path.join(settings.UPLOAD_DIR, safe_filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    db = SessionLocal()
    try:
        resume = Resume(filename=safe_filename, file_path=file_path)
        db.add(resume)
        db.commit()
        db.refresh(resume)
        return {"resume_id": resume.id, "filename": safe_filename}
    finally:
        db.close()

@router.post("/create-job/")
async def create_job(title: str = Form(...), description: str = Form(...)):
    db = SessionLocal()
    try:
        job = JobDescription(title=title, description=description)
        db.add(job)
        db.commit()
        db.refresh(job)
        return {"job_id": job.id}
    finally:
        db.close()

@router.post("/start-match/")
async def start_match(resume_id: int, job_id: int):
    db = SessionLocal()
    try:
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        job = db.query(JobDescription).filter(JobDescription.id == job_id).first()
        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or job not found")
        match = Match(resume_id=resume_id, job_id=job_id, status="pending")
        db.add(match)
        db.commit()
        db.refresh(match)
        match_id = match.id
        resume_path = resume.file_path
        job_description = job.description
    finally:
        db.close()
    # Dispatch async task after session is closed
    process_match.delay(match_id, resume_id, job_id, resume_path, job_description)
    return {"match_id": match_id}
