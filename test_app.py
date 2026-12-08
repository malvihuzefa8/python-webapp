from app import app, APP_VERSION, MESSAGE


def test_home():
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert MESSAGE.encode() in response.data
    assert APP_VERSION.encode() in response.data


def test_health():
    response = app.test_client().get('/health')
    assert response.status_code == 200
    assert response.json == {'status': 'ok'}


def test_version(monkeypatch):
    monkeypatch.setenv('BUILD_VERSION', '42')
    response = app.test_client().get('/api/version')
    assert response.status_code == 200
    assert response.json['version'] == APP_VERSION
    assert response.json['build'] == '42'
    assert response.json['hostname']
