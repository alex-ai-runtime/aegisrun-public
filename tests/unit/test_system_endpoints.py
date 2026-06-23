"""Regression tests for public system endpoints."""

from fastapi.testclient import TestClient

from apps.gateway.aegisrun_gateway.main import create_app


def test_health_returns_service_identity() -> None:
    """The liveness endpoint must return a stable health contract."""
    client = TestClient(create_app())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "aegisrun-gateway"


def test_ready_returns_ready() -> None:
    """The readiness endpoint must remain available for future deployment probes."""
    client = TestClient(create_app())

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
