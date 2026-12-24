from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_read_root_returns_service_metadata() -> None:
    response = client.get("/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["service"] == "fastapi-deploy-learning"
    assert payload["status"] == "ok"


def test_health_check_returns_healthy() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
