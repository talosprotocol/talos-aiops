from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from src import main


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(main, "JOBS", {})
    return TestClient(main.app)


@pytest.mark.parametrize("path", ["/v1/status", "/metrics/integrity"])
@pytest.mark.parametrize(
    "age, value, state",
    [
        (None, 1.0, "unavailable"),
        (1, None, "unavailable"),
        (1, 0.0, "current"),
        (1, 1.0, "current"),
        (61, 1.0, "stale"),
    ],
)
def test_integrity_states(client, monkeypatch, path, age, value, state):
    when = datetime.now(timezone.utc) - timedelta(seconds=age) if age else None
    monkeypatch.setattr(main, "LAST_MEASUREMENT", when)
    monkeypatch.setattr(main.engine, "total_traces", 150)
    samples = [] if value is None else [SimpleNamespace(value=value)]
    monkeypatch.setattr(
        main.AIOPS_INTEGRITY_SCORE,
        "collect",
        lambda: [SimpleNamespace(samples=samples)],
    )
    data = client.get(path).json()
    assert data["measurement_state"] == state
    assert data["integrity_score"] == (value if state == "current" else None)
    assert data["measured_at"] == (when.isoformat() if when else None)
    assert data["model_ready"] is True


def test_demo_requires_explicit_opt_in(client, monkeypatch):
    monkeypatch.delenv("TALOS_AIOPS_DEMO", raising=False)
    body = {"action": "plan_deploy_verify"}
    assert client.post("/v1/trigger", json=body).status_code == 503
    assert client.get("/v1/logs").status_code == 503
    assert not main.JOBS
    monkeypatch.setenv("TALOS_AIOPS_DEMO", "1")
    job = client.post("/v1/trigger", json=body).json()
    assert job["simulated"] is True
    assert main.JOBS[job["job_id"]]["simulated"] is True
    assert all("DEMO" in line for line in client.get("/v1/logs").json())
