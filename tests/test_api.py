from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# Test 1: Root endpoint

def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["status"] == "Success"


# Test 2: Health endpoint

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["model_loaded"] is True


# Test 3: Successful prediction

def test_prediction():

    patient_data = {
        "age": 50,
        "hypertension": 0,
        "heart_disease": 0,
        "bmi": 25.0,
        "HbA1c_level": 5.5,
        "blood_glucose_level": 100
    }

    response = client.post(
        "/predict",
        json=patient_data
    )

    assert response.status_code == 200

    result = response.json()

    assert result["prediction"] in [0, 1]

    assert result["status"] == "success"


# Test 4: Invalid input

def test_invalid_input():

    patient_data = {
        "age": 150,
        "hypertension": 0,
        "heart_disease": 0,
        "bmi": 25.0,
        "HbA1c_level": 5.5,
        "blood_glucose_level": 100
    }

    response = client.post(
        "/predict",
        json=patient_data
    )

    assert response.status_code == 422