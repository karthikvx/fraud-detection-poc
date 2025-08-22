from fastapi.testclient import TestClient
from src.main import app, model
from unittest.mock import patch

client = TestClient(app)

def test_health_check():
    response = client.get("/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

@patch("src.main.model")
def test_detect_fraud_not_fraud(mock_model):
    mock_model.predict.return_value = [0]  # Not fraud
    transaction = {
        "user_id": 123,
        "amount": 50.0,
        "merchant": "Amazon",
        "timestamp": "2023-10-01T12:00:00",
        "hour_of_day": 12
    }
    response = client.post("/detect_fraud/", json=transaction)
    assert response.status_code == 200
    assert response.json() == {"is_fraud": False}

@patch("src.main.model")
def test_detect_fraud_fraud(mock_model):
    mock_model.predict.return_value = [1]  # Fraud
    transaction = {
        "user_id": 456,
        "amount": 5000.0,
        "merchant": "Unknown",
        "timestamp": "2023-10-01T03:00:00",
        "hour_of_day": 3
    }
    response = client.post("/detect_fraud/", json=transaction)
    assert response.status_code == 200
    assert response.json() == {"is_fraud": True}

def test_detect_fraud_model_not_loaded():
    with patch("src.main.model", None):
        transaction = {
            "user_id": 123,
            "amount": 50.0,
            "merchant": "Amazon",
            "timestamp": "2023-10-01T12:00:00",
            "hour_of_day": 12
        }
        response = client.post("/detect_fraud/", json=transaction)
        assert response.status_code == 503
        assert response.json() == {"detail": "Model not loaded"}
