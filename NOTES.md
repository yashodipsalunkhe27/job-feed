# NOTES
**What broke:** (1) city aliases were looked up case-sensitively ("Bangalore" missed). (2) `min_years` took the LAST number, so "0-2 yrs" became 2 and "1-3 years" became 3 and freshers vanished. (3) dedupe compared raw text, so "DATA ANALYST"/"pune" copies stayed.
**What I changed:** alias lookup uses lower case; `min_years` takes the first number; dedupe key is lower-cased company + title + cleaned city (url is not in the key, so utm copies are caught).
**Extra bug found:** `fresher_feed` deduped BEFORE filtering, so a "2+ years" post could win and drop a fresher post for the same company/title/city. Now it filters first (176 posts, not 164).
**Added:** `search(jobs, city, role_contains, fresher_only=True)` in `jobfeed/feed.py` (city uses aliases, newest first) and `GET /jobs?city=Pune&q=analyst` in `jobfeed/api.py` (FastAPI, returns a JSON list). 8 extra tests; original tests untouched.
**Threw away:** a frontend page (I chose the backend track only), and a version that put the URL in the dedupe key (it breaks the "same company + title + city" rule).
**Limits:** I did not deploy it from my side. I assumed the same company+title+city in the same city is one post even if URLs differ. Dates are not validated.
