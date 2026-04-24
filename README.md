# 🤖 AI Resume–Job Matcher

Match your resume to any job description using semantic AI. Built with FastAPI, React, Celery, and Sentence‑BERT.

## 🚀 Features
- Upload PDF resume, paste job description → get similarity score
- Async processing with Celery + Redis
- Radar chart visualisation of section‑wise match
- Dockerised – run with one command

## 🧪 Quick Start
```bash
git clone <your-repo>
cd job-matcher
docker-compose up --build
```
Open http://localhost:3000

## 📸 Demo
(Add a screenshot or GIF here)

## 🛠 Tech Stack
- Backend: FastAPI, PostgreSQL, Celery, Redis
- AI: Sentence‑Transformers (all‑MiniLM‑L6‑v2)
- Frontend: React, TypeScript, Recharts, Tailwind
- DevOps: Docker, GitHub Actions

## 📄 License
MIT