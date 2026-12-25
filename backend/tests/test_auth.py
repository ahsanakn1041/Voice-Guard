from fastapi.testclient import TestClient

from app.auth import create_token, hash_password, verify_password
from app.main import app

client = TestClient(app)

ADMIN = {"email": "admin@voiceguard.local", "password": "change-me-admin"}


def _admin_headers() -> dict:
    token = client.post("/auth/login", json=ADMIN).json()["access_token"]
    return {"Authorization": "Bearer " + token}


def test_password_hash_round_trip():
    stored = hash_password("secret")
    assert verify_password("secret", stored)
    assert not verify_password("other", stored)


def test_login_returns_token():
    response = client.post("/auth/login", json=ADMIN)
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"


def test_login_rejects_wrong_password():
    body = {"email": ADMIN["email"], "password": "wrong"}
    assert client.post("/auth/login", json=body).status_code == 401


def test_me_needs_a_token():
    assert client.get("/auth/me").status_code == 401


def test_admin_route_allows_admin():
    response = client.get("/admin/ping", headers=_admin_headers())
    assert response.status_code == 200
    assert response.json()["admin"] == ADMIN["email"]


def test_admin_route_blocks_other_roles():
    token = create_token("user@example.com", "user")
    headers = {"Authorization": "Bearer " + token}
    assert client.get("/admin/ping", headers=headers).status_code == 403


def test_admin_route_blocks_missing_and_bad_tokens():
    assert client.get("/admin/ping").status_code == 401
    bad = {"Authorization": "Bearer not-a-token"}
    assert client.get("/admin/ping", headers=bad).status_code == 401
