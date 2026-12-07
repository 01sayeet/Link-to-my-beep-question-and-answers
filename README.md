# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. See `ISSUE.md`.

## Backend track
`search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`, served by `app.py` (Flask):

    pip install -r requirements.txt
    python app.py                       # http://localhost:5000
    curl "localhost:5000/jobs?city=Pune&q=analyst"

Returns a JSON list, newest first. Optional `fresher_only=false` includes experienced posts.
Deploy: `Procfile` + `requirements.txt` work as-is on Render/Railway (`gunicorn app:app`).
