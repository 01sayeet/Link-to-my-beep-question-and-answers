from jobfeed.feed import load, search, fresher_feed
from app import app

JOBS = [
    {"id": "1", "title": "Data Analyst", "company": "Acme", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "u1"},
    {"id": "2", "title": "Backend Engineer", "company": "Acme", "city": "pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "u2"},
    {"id": "3", "title": "Senior Data Analyst", "company": "Kite", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-25", "url": "u3"},
    {"id": "4", "title": "Frontend Developer", "company": "Kite", "city": "bangalore", "experience": "1-3 years", "posted_on": "2026-11-15", "url": "u4"},
    {"id": "5", "title": "data analyst", "company": "ACME", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-12", "url": "u5?utm=x"},
]


def test_defaults_are_fresher_only_and_newest_first():
    out = search(JOBS)
    assert [j["id"] for j in out] == ["2", "4", "1"]  # 3 is not a fresher post, 5 duplicates 1
    assert [j["posted_on"] for j in out] == sorted((j["posted_on"] for j in out), reverse=True)


def test_city_is_case_and_alias_insensitive():
    assert [j["id"] for j in search(JOBS, city="PuNe")] == ["2", "1"]
    assert [j["id"] for j in search(JOBS, city="Bangalore")] == ["4"]
    assert [j["id"] for j in search(JOBS, city="Bengaluru")] == ["4"]


def test_role_contains_is_case_insensitive_substring():
    assert [j["id"] for j in search(JOBS, role_contains="ANALYST")] == ["1"]
    assert [j["id"] for j in search(JOBS, city="Pune", role_contains="engineer")] == ["2"]


def test_fresher_only_false_includes_experienced_posts():
    ids = [j["id"] for j in search(JOBS, fresher_only=False)]
    assert ids == ["3", "2", "4", "1"]


def test_blank_filters_are_ignored_and_input_is_not_mutated():
    before = [dict(j) for j in JOBS]
    assert search(JOBS, city="", role_contains="  ") == search(JOBS)
    assert JOBS == before


def test_no_match_returns_empty_list():
    assert search(JOBS, city="Chennai") == []


def test_search_matches_fresher_feed_on_real_data():
    jobs = load("data/jobs.json")
    assert len(search(jobs)) == len(fresher_feed(jobs))


def test_endpoint():
    client = app.test_client()
    r = client.get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200
    data = r.get_json()
    assert data and all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)
    assert len(client.get("/jobs").get_json()) > len(data)
    assert len(client.get("/jobs?fresher_only=false").get_json()) > len(client.get("/jobs").get_json())
