from flask import Flask, jsonify, request

app = Flask(__name__)
EVENTS = []


@app.post("/alert")
def alert():
    payload = request.get_json(force=True, silent=True) or {}
    EVENTS.append(payload)
    return jsonify(received=True, total_events=len(EVENTS))


@app.get("/events")
def events():
    return jsonify(total=len(EVENTS), items=EVENTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9001)
