# NOTES
- **Broke 1:** `min_years` took the LAST number in a range, so "0-2 yrs" -> 2 and "1-3 years" -> 3. Real fresher posts were dropped from the feed.
- **Broke 2:** `normalize_city` looked aliases up case-sensitively, so "Bangalore" (capital B) never became "Bengaluru". Only exact lowercase worked.
- **Broke 3:** `dedupe` compared raw strings, so "PUNE" vs "Pune" or "DATA ANALYST" vs "Data Analyst" counted as different posts.
- **Changed:** `min_years` uses the first number; city aliases match on lowercase; dedupe key is lowercase company + title + normalized city (first listing kept). 325 posts -> 231 unique -> 164 fresher.
- **Added:** `search()` in `feed.py` (city + title substring + fresher_only, newest first, inputs not mutated) and Flask `GET /jobs?city=&q=` in `app.py`, plus `tests/test_search.py`. Original tests untouched.
- **Threw away:** putting the URL in the dedupe key (every post has a unique URL, so it would never dedupe) and a `{count, jobs}` response wrapper (a bare JSON list is simpler).
- **Limits:** not deployed yet. Dedupe also merges "Navi Mumbai" with "Mumbai" because the starter already aliased them. I have not seen your hidden tests.
