from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.auth import router as auth_router
from app.api.v1.upload import router as upload_router
from app.api.v1.chat import router as chat_router
from app.api.v1.matching import router as matching_router
from app.api.v1.evaluation import router as evaluation_router
from app.api.v1.resume import router as resume_router
from app.api.v1.interview import router as interview_router
from app.api.v1.skill_gap import router as skill_gap_router
from app.api.v1.learning_roadmap import router as learning_roadmap_router

app = FastAPI(
    title="AI Recruitment Platform API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(matching_router)
app.include_router(evaluation_router)
app.include_router(resume_router)
app.include_router(interview_router)
app.include_router(skill_gap_router)
app.include_router(learning_roadmap_router)