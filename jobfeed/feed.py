"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    # FIX 1: look the alias up in lower case, so "Bangalore" / "BANGALORE" match too.
    c = " ".join(city.split())  # strip + collapse inner spaces
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # FIX 2: the FIRST number is the minimum ("0-2 yrs" -> 0). It was taking the last one.
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _dedupe_key(job):
    # FIX 3: compare company + title + city in lower case, using the cleaned city name.
    # The url is NOT part of the key, so "?utm_source=feed" copies are caught too.
    return (
        " ".join(job["company"].lower().split()),
        " ".join(job["title"].lower().split()),
        normalize_city(job["city"]).lower(),
    )


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    # FIX 4: filter to freshers FIRST, then dedupe. Before, a "2+ years" post could win
    # the dedupe and knock out a fresher post for the same company/title/city.
    freshers = [j for j in jobs if is_fresher(j)]
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(freshers)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs. Newest first.

    city           -- matches after cleaning, so "bangalore" finds "Bengaluru". Case-insensitive.
    role_contains  -- case-insensitive text that must appear in the job title.
    fresher_only   -- True (default) keeps only fresher posts.
    """
    pool = [j for j in jobs if is_fresher(j)] if fresher_only else list(jobs)
    results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(pool)]

    if city and city.strip():
        wanted = normalize_city(city).lower()
        results = [j for j in results if j["city"].lower() == wanted]

    if role_contains and role_contains.strip():
        needle = role_contains.strip().lower()
        results = [j for j in results if needle in j["title"].lower()]

    # Newest first. ISO dates sort correctly as text; id is only a stable tie-breaker.
    results.sort(key=lambda j: (j.get("posted_on", ""), j.get("id", "")), reverse=True)
    return results
