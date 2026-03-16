from fastapi import FastAPI

from app.modules.study.router import study_router

app = FastAPI(title="Assignment 3 - Study Planner")
app.include_router(study_router)