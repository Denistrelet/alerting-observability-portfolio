# Incident Response Runbook

## Trigger
Alert fires for `HighErrorRate`.

## Steps
1. Check current alert status in Prometheus.
2. Confirm alert payload in webhook receiver (`/events`).
3. Verify API health and recent deployment changes.
4. Roll back or mitigate if error spike is sustained.
5. Record incident timeline and MTTR.

## Metrics to track
- Mean time to detect (MTTD)
- Mean time to respond (MTTR)
- 5xx error trend and recurrence
