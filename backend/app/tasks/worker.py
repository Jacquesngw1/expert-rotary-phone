from celery import Celery
from app.config import settings
from app.database import SessionLocal
from app.models import Match
from app.services.parser import extract_text_from_pdf
from app.services.matcher import compute_similarity

celery_app = Celery('worker', broker=settings.REDIS_URL, backend=settings.REDIS_URL)

@celery_app.task(bind=True)
def process_match(self, match_id: int, resume_id: int, job_id: int, resume_path: str, job_text: str):
    db = SessionLocal()
    try:
        resume_text = extract_text_from_pdf(resume_path)
        score = compute_similarity(resume_text, job_text)
        match = db.query(Match).filter(Match.id == match_id).first()
        if match:
            match.similarity = score
            match.status = "completed"
            db.commit()
        return score
    except Exception as e:
        match = db.query(Match).filter(Match.id == match_id).first()
        if match:
            match.status = "failed"
            db.commit()
        raise e
    finally:
        db.close()
