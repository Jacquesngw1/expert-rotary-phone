from fastapi import APIRouter, HTTPException
from app.database import SessionLocal
from app.models import Match

router = APIRouter()

@router.get("/match/{match_id}")
async def get_match_status(match_id: int):
    db = SessionLocal()
    try:
        match = db.query(Match).filter(Match.id == match_id).first()
    finally:
        db.close()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    return {
        "id": match.id,
        "status": match.status,
        "similarity": match.similarity,
        "resume_id": match.resume_id,
        "job_id": match.job_id,
    }
