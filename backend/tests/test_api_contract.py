"""Contract tests for the local CredGuard API. Run from the project root with pytest."""
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from fastapi.testclient import TestClient
from app import app


def test_health_endpoint_reports_service_state():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        body = response.json()
        assert body["status"] == "ok"
        assert "model_loaded" in body
        assert "dataset_loaded" in body


def test_root_and_openapi_are_available():
    with TestClient(app) as client:
        assert client.get("/").status_code == 200
        assert client.get("/openapi.json").status_code == 200


def test_predict_rejects_missing_or_extra_fields():
    with TestClient(app) as client:
        response = client.post("/predict", json={"AGE": 35})
        assert response.status_code == 422


def test_batch_rejects_empty_payload():
    with TestClient(app) as client:
        response = client.post("/predict/batch", json=[])
        assert response.status_code in (400, 422)
