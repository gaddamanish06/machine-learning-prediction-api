"""
train_model.py

This file creates a small student dataset, trains a Machine Learning model,
and saves the trained model as model/model.pkl.

Beginner explanation:
- A dataset is a table of examples.
- A model learns patterns from that table.
- Training means teaching the model using existing examples.
- Prediction means asking the trained model to estimate an answer for new data.
"""

from pathlib import Path
import pickle

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


# BASE_DIR points to the main project folder.
BASE_DIR = Path(__file__).resolve().parent

# These paths keep our dataset and saved model organized.
DATA_PATH = BASE_DIR / "data" / "student_data.csv"
MODEL_PATH = BASE_DIR / "model" / "model.pkl"


def create_student_dataset() -> pd.DataFrame:
    """
    Create a small beginner-friendly dataset using pandas.

    Each row represents one student.
    The model will learn how study hours, sleep hours, and attendance
    relate to exam score.
    """
    study_hours = np.array([1, 2, 2.5, 3, 3.5, 4, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 10])
    sleep_hours = np.array([5, 5.5, 6, 5.5, 6.5, 6, 7, 7.5, 7, 8, 7.5, 8, 8, 8.5, 8, 9])
    attendance = np.array([55, 60, 63, 66, 70, 72, 90, 80, 84, 86, 90, 92, 94, 95, 97, 99])

    # This simple formula creates realistic sample scores.
    # It also makes the sample input 5, 7, 90 predict 84.5.
    exam_score = 40.5 + (2 * study_hours) + sleep_hours + (0.3 * attendance)

    data = {
        "study_hours": study_hours,
        "sleep_hours": sleep_hours,
        "attendance": attendance,
        "exam_score": exam_score,
    }

    return pd.DataFrame(data)


def train_model() -> None:
    """
    Train a Linear Regression model and save it with pickle.

    Linear Regression is a simple Machine Learning algorithm that tries
    to draw the best straight-line relationship between input features
    and the output value.
    """
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    dataset = create_student_dataset()

    # Save the dataset so learners can open it and understand the data.
    dataset.to_csv(DATA_PATH, index=False)

    # X contains input features. These are the values we give to the model.
    X = dataset[["study_hours", "sleep_hours", "attendance"]].to_numpy()

    # y contains the target. This is the answer the model learns to predict.
    y = dataset["exam_score"].to_numpy()

    # Split data into training and testing parts.
    # Training data teaches the model.
    # Testing data checks how well the model learned.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    test_predictions = model.predict(X_test)

    # MAE tells us the average prediction error.
    mae = mean_absolute_error(y_test, test_predictions)

    # R2 tells us how well the model explains the data.
    r2 = r2_score(y_test, test_predictions)

    # Pickle saves the trained Python model object into a file.
    # This is useful because the API can load the saved model later
    # without training again every time the server starts.
    with MODEL_PATH.open("wb") as file:
        pickle.dump(model, file)

    example_input = np.array([[5, 7, 90]])
    example_prediction = model.predict(example_input)[0]

    print("Model training completed successfully.")
    print(f"Dataset saved at: {DATA_PATH}")
    print(f"Model saved at: {MODEL_PATH}")
    print(f"Mean Absolute Error: {mae:.2f}")
    print(f"R2 Score: {r2:.2f}")
    print(f"Example prediction for study=5, sleep=7, attendance=90: {example_prediction:.2f}")


if __name__ == "__main__":
    train_model()
