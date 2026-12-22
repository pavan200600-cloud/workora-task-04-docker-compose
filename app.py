import os

import redis
from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "Workora Task 4 - Docker Compose App")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)


@app.route("/")
def home():
    visits = redis_client.incr("visits")
    return jsonify(
        app=APP_NAME,
        message="Multi-container app is running with Docker Compose",
        visits=visits,
    )


@app.route("/health")
def health():
    try:
        redis_client.ping()
        return jsonify(status="ok", redis="connected"), 200
    except redis.RedisError:
        return jsonify(status="error", redis="disconnected"), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)