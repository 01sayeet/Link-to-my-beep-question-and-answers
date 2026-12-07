"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def _squash(text):
    """Trim and collapse inner whitespace so 'New  Delhi ' == 'New Delhi'."""
    return " ".join((text or "").split())

def normalize_city(city):
    c = _squash(city)
    # Aliases are looked up case-insensitively; everything else is Title Case.
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # The FIRST number is the lower bound: "0-2 yrs" -> 0, "1-3 years" -> 1, "5+ years" -> 5.
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city).

    Matching ignores case, extra spaces and city spelling (Bangalore == Bengaluru).
    The URL is not part of the key, so tracking params like ?utm_source=... never
    make a duplicate look different. The first listing is kept.
    """
    seen, out = set(), []
    for j in jobs:
        k = (_squash(j["company"]).lower(), _squash(j["title"]).lower(), normalize_city(j["city"]).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs):
    """Deduplicated copies of the posts with a normalized city (inputs are not mutated)."""
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter the cleaned feed by city and/or a word in the job title, newest first.

    city           -- matched after normalizing, so "pune", "PUNE" and "Bangalore" all work.
    role_contains  -- case-insensitive substring of the title, e.g. "analyst".
    fresher_only   -- True (default) keeps only fresher posts; False searches every post.
    Blank or None filters are ignored. Returns new dicts sorted by posted_on, newest first.
    """
    rows = fresher_feed(jobs) if fresher_only else _clean(jobs)

    wanted_city = normalize_city(city) if city and city.strip() else None
    if wanted_city:
        rows = [j for j in rows if j["city"] == wanted_city]

    needle = _squash(role_contains).lower()
    if needle:
        rows = [j for j in rows if needle in _squash(j["title"]).lower()]

    # Stable sort: posts with the same date keep their original order.
    return sorted(rows, key=lambda j: j.get("posted_on") or "", reverse=True)
