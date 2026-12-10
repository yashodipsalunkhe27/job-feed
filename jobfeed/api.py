"""GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first.

Run locally:  uvicorn jobfeed.api:app --reload
"""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from jobfeed.feed import load, search

DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json"  # works from any folder
JOBS = load(DATA)

app = FastAPI(title="Fresher job feed")


@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/")
def root():
    return {"try": "/jobs?city=Pune&q=analyst", "docs": "/docs"}
