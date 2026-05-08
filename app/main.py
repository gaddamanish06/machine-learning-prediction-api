"""
app/main.py

This file contains the FastAPI application.

Beginner explanation:
- An API lets one program talk to another program.
- JSON is a common text format used to send data over the internet.
- FastAPI receives JSON from the user, validates it, and sends JSON back.
- Swagger documentation is created automatically by FastAPI at /docs.
"""

from pathlib import Path
import pickle

from fastapi import FastAPI, HTTPException
import numpy as np
from pydantic import BaseModel, Field


# This path points to the saved model file created by train_model.py.
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "model.pkl"


class StudentData(BaseModel):
    """
    This Pydantic model describes the JSON input required by /predict.

    Pydantic checks that the user sends valid numbers before our ML model
    tries to make a prediction.
    """

    study_hours: float = Field(
        ...,
        gt=0,
        le=24,
        description="Number of hours the student studies per day.",
        examples=[5],
    )
    sleep_hours: float = Field(
        ...,
        gt=0,
        le=24,
        description="Number of hours the student sleeps per day.",
        examples=[7],
    )
    attendance: float = Field(
        ...,
        ge=0,
        le=100,
        description="Student attendance percentage.",
        examples=[90],
    )


class PredictionResult(BaseModel):
    """This Pydantic model describes the JSON response returned by /predict."""

    predicted_score: float = Field(
        ...,
        description="Predicted exam score out of 100.",
        examples=[84.5],
    )


app = FastAPI(
    title="Machine Learning Prediction API",
    description=(
        "A beginner-friendly API that predicts student exam scores using "
        "a scikit-learn Linear Regression model."
    ),
    version="1.0.0",
)


def load_model():
    """
    Load model.pkl from the model folder.

    We load the pickle file because it contains the trained model.
    This avoids training the model again inside the API.
    """
    if not MODEL_PATH.exists():
        raise FileNotFoundError("model.pkl was not found. Run python train_model.py first.")

    with MODEL_PATH.open("rb") as file:
        return pickle.load(file)


@app.get("/")
def home():
    """
    Simple home endpoint.

    Open http://127.0.0.1:8000/ in a browser to check if the API is running.
    """
    return {
        "message": "Welcome to the Machine Learning Prediction API",
        "description": "Send student details to /predict to get a predicted exam score.",
        "swagger_docs": "/docs",
    }


@app.post("/predict", response_model=PredictionResult)
def predict_score(student: StudentData):
    """
    Predict exam score from JSON input.

    Example JSON input:
    {
        "study_hours": 5,
        "sleep_hours": 7,
        "attendance": 90
    }
    """
    try:
        model = load_model()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    try:
        # The model expects a 2D array: [[study_hours, sleep_hours, attendance]]
        input_data = np.array(
            [[student.study_hours, student.sleep_hours, student.attendance]]
        )

        # Prediction means the model estimates the exam score for this input.
        predicted_score = model.predict(input_data)[0]

        # Exam scores should stay between 0 and 100.
        predicted_score = max(0, min(100, predicted_score))

        return {"predicted_score": round(float(predicted_score), 2)}

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Something went wrong while making the prediction: {str(exc)}",
        ) from exc
