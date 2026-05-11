from app import app
import pytest

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_app_exists():
    assert app is not None

def test_routes_registered():
    rules = [str(r) for r in app.url_map.iter_rules()]
    assert '/api/data' in rules
    assert '/api/health' in rules

def test_health_endpoint(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'ok'
    assert data['student'] == 'Каримова Роза'
    assert data['group'] == 'COMSE-23'

def test_post_without_text(client):
    response = client.post('/api/data',
        json={'text': ''},
        content_type='application/json')
    assert response.status_code == 400
