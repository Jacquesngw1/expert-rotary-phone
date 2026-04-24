from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import upload, status
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume-Job Matcher")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api", tags=["upload"])
app.include_router(status.router, prefix="/api", tags=["status"])

@app.get("/")
def root():
    return {"message": "AI Resume Matcher API"}
