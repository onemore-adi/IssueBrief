from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    # 1. Arrange & Act: send a GET request to /health
    response = client.get("/health")

    # 2. Assert: verify the status code and JSON body
    assert response.status_code == 200
    assert response.json() == {"status": "0k"}