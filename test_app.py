import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    rv = client.get('/')
    assert b"Hola Mundo" in rv.data

def test_suma(client):
    rv = client.get('/suma/5/5')
    assert b"10" in rv.data