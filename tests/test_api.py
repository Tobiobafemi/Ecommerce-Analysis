import os

os.environ.setdefault("SESSION_SECRET", "test-only-secret-key")

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200


def test_unauthenticated_analytics():
    response = client.get("/analytics/summary")
    assert response.status_code == 401


def test_unauthenticated_features():
    response = client.get("/analytics/features")
    assert response.status_code == 401


def test_unauthenticated_dashboard():
    response = client.get(
        "/dashboard",
        follow_redirects=False
    )

    assert response.status_code in (302, 303, 307)
    assert response.headers["location"] == "/login"