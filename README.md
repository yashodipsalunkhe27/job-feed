# Job Feed (Fresher Jobs) - Backend Track

A small Python job feed that cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed. It also has a search function and a `/jobs` API.

## Run it

```
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -v
python -m uvicorn jobfeed.api:app --reload
```

Then open: http://127.0.0.1:8000/jobs?city=Pune&q=analyst

## API

`GET /jobs?city=Pune&q=analyst`

| Param | Meaning |
|---|---|
| `city` | Optional. Case-insensitive, aliases work (`bangalore` finds `Bengaluru`) |
| `q` | Optional. Text that must appear in the job title (case-insensitive) |
| `fresher_only` | Optional. Default `true` |

Returns a JSON list, newest first.

## Code

- `jobfeed/feed.py` has the cleaning functions and `search(jobs, city=None, role_contains=None, fresher_only=True)`
- `jobfeed/api.py` is the FastAPI app
- `tests/` has the original tests (not edited) plus extra tests for `search` and the API

## Notes

See `NOTES.md` for what broke, what I changed and what I threw away.

Live URL: ([add here if you deploy](https://job-feed-pz0n.onrender.com))
