from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    result = client.get("/health")
    assert result.status_code == 200
    assert result.json() == {"status": "ok"}