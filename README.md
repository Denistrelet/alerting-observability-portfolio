# Alerting and Observability Portfolio Project

Production-style starter for automated alerting and error reporting.

## Stack
- Python Flask API
- Prometheus metrics and alert rules
- Alertmanager routing
- Local webhook receiver (PagerDuty-style placeholder)
- Pytest + GitHub Actions

## Quick Start

```bash
cd /Users/denst/Projects/alerting-observability-portfolio
docker compose up -d --build
```

Open:
- API health: `http://localhost:8000/health`
- API metrics: `http://localhost:8000/metrics`
- Prometheus: `http://localhost:9090`
- Alert webhook logs: `http://localhost:9001/events`

## Trigger a test alert

```bash
for i in {1..8}; do curl -s -o /dev/null -w "%{http_code}\n" http://localhost:8000/error; done
```

Wait 1-2 minutes, then check webhook events.
