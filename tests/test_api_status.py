from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_status_endpoint_returns_default_state():
    response = client.get("/api/status")
    assert response.status_code == 200

    data = response.json()
    assert data["scenario"] == "nominal"
    assert data["report"]["status"] == "GREEN"


def test_simulate_failure_changes_state_to_degraded():
    response = client.post("/api/simulate/failure")
    assert response.status_code == 200

    data = response.json()
    assert data["scenario"] == "degraded"
    assert data["report"]["status"] == "YELLOW"


def test_load_critical_scenario():
    response = client.post("/api/scenario/critical")
    assert response.status_code == 200

    data = response.json()
    assert data["report"]["status"] == "RED"


def test_unknown_scenario_returns_404():
    response = client.post("/api/scenario/unknown")
    assert response.status_code == 404
