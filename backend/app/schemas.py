from pydantic import BaseModel
from typing import Optional

class ResumeCreate(BaseModel):
    filename: str

class JobCreate(BaseModel):
    title: str
    description: str

class MatchResponse(BaseModel):
    id: int
    resume_id: int
    job_id: int
    similarity: Optional[float]
    status: str
