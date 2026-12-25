from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_app_title():
    assert app.title == "VOICE GUARD API"


def test_unknown_route_returns_404():
    response = client.get("/does-not-exist")
    assert response.status_code == 404


def test_health_rejects_post():
    response = client.post("/health")
    assert response.status_code == 405


def test_openapi_schema_lists_health_route():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/health" in response.json()["paths"]
