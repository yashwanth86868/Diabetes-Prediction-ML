from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import numpy as np
import pandas as pd
import pickle
from pathlib import Path


# =====================================
# 1. INITIALIZE FASTAPI
# =====================================

app = FastAPI(
    title="Diabetes Prediction API",
    description="ML-powered Diabetes Prediction API",
    version="1.0.0"
)


# =====================================
# 2. LOAD MODEL AND SCALER
# =====================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "final_model.pkl"
SCALER_PATH = BASE_DIR / "scaler.pkl"


try:

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    with open(SCALER_PATH, "rb") as file:
        scaler = pickle.load(file)

except FileNotFoundError as error:
    raise RuntimeError(f"Required artifact not found: {error}")


# =====================================
# 3. INPUT VALIDATION
# =====================================

class PatientData(BaseModel):

    age: float = Field(ge=0, le=100)

    hypertension: int = Field(ge=0, le=1)

    heart_disease: int = Field(ge=0, le=1)

    bmi: float = Field(ge=10, le=70)

    HbA1c_level: float = Field(ge=3, le=20)

    blood_glucose_level: float = Field(ge=30, le=500)


# =====================================
# 4. ROOT ENDPOINT
# =====================================

@app.get("/")
def home():

    return {
        "message": "Diabetes Prediction API is running",
        "status": "Success"
    }


# =====================================
# 5. HEALTH CHECK
# =====================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "scaler_loaded": scaler is not None
    }


# =====================================
# 6. PREDICTION ENDPOINT
# =====================================

@app.post("/predict")
def predict_diabetes(data: PatientData):

    try:

        input_data = pd.DataFrame(
            [[
                data.age,
                data.hypertension,
                data.heart_disease,
                data.bmi,
                data.HbA1c_level,
                data.blood_glucose_level
            ]],

            columns=[
                "age",
                "hypertension",
                "heart_disease",
                "bmi",
                "HbA1c_level",
                "blood_glucose_level"
            ]
        )

        # Feature scaling

        scaled_data = scaler.transform(input_data)

        # Prediction

        prediction = model.predict(scaled_data)[0]

        probability = None

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(scaled_data)[0]

            positive_index = list(model.classes_).index(1)

            probability = float(probabilities[positive_index])

        result = (
            "Diabetic"
            if prediction == 1
            else "Not Diabetic"
        )

        return {

            "prediction": int(prediction),

            "result": result,

            "probability": probability,

            "status": "success"

        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )