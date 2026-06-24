from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_register_and_login_flow():
    email = "new.student@admita.ai"
    password = "securepass123"

    register = client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": "New Student"},
    )
    assert register.status_code == 200

    login = client.post("/api/v1/auth/login/json", json={"email": email, "password": password})
    assert login.status_code == 200
    token = login.json()["access_token"]

    profile = client.get("/api/v1/profile/me", headers={"Authorization": f"Bearer {token}"})
    assert profile.status_code == 200
