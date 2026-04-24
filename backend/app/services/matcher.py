import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from .embedder import Embedder

embedder = Embedder()

def compute_similarity(resume_text: str, job_text: str) -> float:
    emb_resume = embedder.encode(resume_text)
    emb_job = embedder.encode(job_text)
    sim = cosine_similarity([emb_resume], [emb_job])[0][0]
    return float(sim)
