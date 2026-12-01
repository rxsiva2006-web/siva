
import json
import requests

from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from services.job_matcher import match_job
from services.github_analyzer import analyze_github
from services.skill_gap import analyze_skill_gap
from services.learning_recommender import recommend_learning


app = FastAPI(
    title="Job Matching System",
    description="Member 4 - Job Matching and Skill Gap API",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "data" / "jobs.json", "r") as file:
    JOBS = json.load(file)


class Candidate(BaseModel):
    skills: list[str]


class GapRequest(BaseModel):
    skills: list[str]
    job_ids: list[str]


class LearningRequest(BaseModel):
    missing_skills: list[str]


@app.get("/")
def home():
    return {
        "message": "Job Matching API is running successfully"
    }


@app.get("/jobs")
def get_jobs():
    return {
        "total_jobs": len(JOBS),
        "jobs": JOBS
    }


@app.post("/match")
def get_matches(candidate: Candidate):

    results = [
        match_job(candidate.skills, job)
        for job in JOBS
    ]

    results.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return {
        "candidate_skills": candidate.skills,
        "matching_jobs": results
    }


@app.get("/github/{username}")
def github_profile(username: str):

    try:
        return analyze_github(username)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="GitHub API unavailable"
        )


@app.post("/skill-gap")
def skill_gap(data: GapRequest):

    selected_jobs = [
        job for job in JOBS
        if job["job_id"] in data.job_ids
    ]

    if not selected_jobs:
        raise HTTPException(
            status_code=404,
            detail="No matching jobs found"
        )

    return analyze_skill_gap(
        data.skills,
        selected_jobs
    )


@app.post("/learning-plan")
def learning_plan(data: LearningRequest):

    return {
        "learning_plan": recommend_learning(
            data.missing_skills
        )
    }
