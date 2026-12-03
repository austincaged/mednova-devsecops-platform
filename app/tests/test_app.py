
import pytest
from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "running"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_readiness(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_application_info(client):
    response = client.get("/api/info")
    assert response.status_code == 200
    assert response.json["application"] == "MedNova Technologies API"
    assert "version" in response.json
    assert "environment" in response.json


def test_invalid_endpoint(client):
    response = client.get("/invalid")
    assert response.status_code == 404
    assert response.json["error"] == "Resource not found"

