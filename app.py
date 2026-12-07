"""GET /jobs?city=Pune&q=analyst  ->  JSON list of fresher jobs, newest first."""
import os
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
# Absolute path so it works no matter where the server is started from.
_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")
JOBS = load(_DATA)

_FALSE = {"0", "false", "no", "off"}


@app.get("/")
def index():
    return jsonify({"usage": "GET /jobs?city=Pune&q=analyst[&fresher_only=false]"})


@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in _FALSE
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
