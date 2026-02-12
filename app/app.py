from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

REQUESTS = Counter("api_requests_total", "Total API requests", ["endpoint", "status"])
LATENCY = Histogram("api_request_latency_seconds", "Request latency", ["endpoint"])


@app.get("/health")
def health():
    with LATENCY.labels("health").time():
        REQUESTS.labels("health", "200").inc()
        return jsonify(status="ok")


@app.get("/ready")
def ready():
    with LATENCY.labels("ready").time():
        REQUESTS.labels("ready", "200").inc()
        return jsonify(ready=True)


@app.get("/error")
def error():
    with LATENCY.labels("error").time():
        REQUESTS.labels("error", "500").inc()
        return jsonify(error="simulated"), 500


@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
