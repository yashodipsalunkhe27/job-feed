# job-feed-starter (backend track)

Cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

    pip install -r requirements.txt -r requirements-dev.txt
    pytest -q                                   # 11 pass
    uvicorn jobfeed.api:app --reload            # then open /jobs?city=Pune&q=analyst

Deploy (Render): New Web Service -> connect repo -> Build `pip install -r requirements.txt`
-> Start `uvicorn jobfeed.api:app --host 0.0.0.0 --port $PORT`.
See `NOTES.md` for what broke and what changed.
