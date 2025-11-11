<<<<<<< HEAD
from flask import Flask, jsonify
import redis
import os
import logging

os.makedirs("/var/log/app", exist_ok=True)

logging.basicConfig(filename="/var/log/app/app.log", level=logging.INFO)

app = Flask(__name__)
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = os.getenv("REDIS_PORT", "6379")

# Handle Docker's tcp:// format (e.g., tcp://172.17.0.2:6379)
if "://" in redis_port:
    redis_port = redis_port.split(":")[-1]

r = redis.Redis(host=redis_host, port=int(redis_port))


@app.route("/")
def index():
    try:
        count = r.incr("visits")
        logging.info(f"Visit number: {count}")
    except Exception as e:
        logging.error(f"Redis error: {e}")
        return jsonify({"error": str(e)}), 500
    return jsonify({"message": "Hello from Flask + Redis!", "visits": count})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
=======
from fastapi import FastAPI
from redis import Redis
import os
import uvicorn

app = FastAPI()

# Configuration from environment variables
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

redis = Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.get("/")
def hello():
    redis.incr('hits')
    hits = redis.get('hits')
    return {"message": f"Hello! This page has been visited {hits} times.", "hits": int(hits)}

@app.get("/health")
def health():
    try:
        redis.ping()
        return {"status": "healthy", "redis": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "redis": "disconnected", "error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
>>>>>>> fe390cf78f976b36806d6aef82041cf7ca0872b7
