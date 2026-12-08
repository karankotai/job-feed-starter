# HTTP API for the fresher job feed.
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({"message": "Hello, world!"})

@app.get("/jobs")
def list_jobs():
    results = search(
        load(),
        city=request.args.get("city"),
        role_contains=request.args.get("q"),
    )
    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
