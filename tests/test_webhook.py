from app.webhook_receiver import app


def test_alert_event_ingest():
    client = app.test_client()
    resp = client.post('/alert', json={'alerts': [{'status': 'firing'}]})
    assert resp.status_code == 200

    ev = client.get('/events')
    assert ev.status_code == 200
    assert ev.get_json()['total'] >= 1
