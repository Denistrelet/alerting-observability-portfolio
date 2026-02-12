from app.app import app


def test_health_endpoint():
    client = app.test_client()
    resp = client.get('/health')
    assert resp.status_code == 200
    assert resp.get_json()['status'] == 'ok'


def test_error_endpoint():
    client = app.test_client()
    resp = client.get('/error')
    assert resp.status_code == 500
