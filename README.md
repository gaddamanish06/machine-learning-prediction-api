# Machine Learning Prediction API

This is a beginner-friendly but professional Machine Learning API project built with Python and FastAPI.

The project predicts a student's exam score using:

- study_hours
- sleep_hours
- attendance

The API accepts JSON input and returns a JSON response with the predicted score.

## What This Project Teaches

This project is useful if you are learning machine learning and APIs for the first time.

You will learn:

- How to create a small dataset using pandas
- How to train a Linear Regression model using scikit-learn
- How to save a trained model using pickle
- How to build an API using FastAPI
- How to validate JSON input using Pydantic
- How to test an API using Swagger UI or Postman
- How a simple frontend can connect to an API

## Beginner Concepts

### What Is Machine Learning?

Machine Learning is a way to teach a computer to find patterns in data.

In this project, the model learns from student examples. It learns how study hours, sleep hours, and attendance are related to exam scores.

### What Is Prediction?

Prediction means giving new input data to a trained model and asking it to estimate an output.

Example:

```json
{
  "study_hours": 5,
  "sleep_hours": 7,
  "attendance": 90
}
```

The model uses these values to predict an exam score.

### What Is JSON?

JSON stands for JavaScript Object Notation.

It is a simple text format used to send data between applications.

Example JSON input:

```json
{
  "study_hours": 5,
  "sleep_hours": 7,
  "attendance": 90
}
```

Example JSON output:

```json
{
  "predicted_score": 84.5
}
```

### Why Use FastAPI?

FastAPI is a Python framework used to build APIs quickly.

We use FastAPI because:

- It is beginner-friendly
- It is fast and modern
- It automatically creates Swagger documentation
- It works well with Pydantic validation
- It is commonly used in real backend and ML projects

### Why Use Pickle?

Training a model takes time.

Pickle lets us save the trained model into a file called `model.pkl`.

After saving the model, the API can load `model.pkl` and make predictions without training the model again.

## Project Structure

```text
project/
|
|-- app/
|   |-- main.py
|
|-- model/
|   |-- model.pkl
|
|-- data/
|   |-- student_data.csv
|
|-- train_model.py
|-- streamlit_app.py
|-- requirements.txt
|-- README.md
```

## What Each File Does

### app/main.py

This file contains the FastAPI application.

It creates:

- `GET /`
- `POST /predict`

It also:

- Loads `model/model.pkl`
- Accepts JSON input
- Validates input using Pydantic
- Returns the predicted score as JSON
- Handles errors clearly

### train_model.py

This file creates the dataset, trains the Linear Regression model, and saves the model.

It creates:

- `data/student_data.csv`
- `model/model.pkl`

### data/student_data.csv

This file stores the student dataset.

Columns:

- `study_hours`
- `sleep_hours`
- `attendance`
- `exam_score`

### model/model.pkl

This file stores the trained machine learning model.

The API loads this file to make predictions.

### streamlit_app.py

This is an optional simple frontend.

It provides a form where users can enter student details and get a predicted score.

## Technologies Used

- Python
- FastAPI
- Pydantic
- scikit-learn
- pandas
- numpy
- uvicorn
- pickle
- Streamlit
- requests

## Setup Steps

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install packages

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python train_model.py
```

This command creates:

```text
data/student_data.csv
model/model.pkl
```

### 5. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## API Endpoints

### GET /

Use this endpoint to check if the API is running.

URL:

```text
http://127.0.0.1:8000/
```

Example response:

```json
{
  "message": "Welcome to the Machine Learning Prediction API",
  "description": "Send student details to /predict to get a predicted exam score.",
  "swagger_docs": "/docs"
}
```

### POST /predict

Use this endpoint to predict a student exam score.

URL:

```text
http://127.0.0.1:8000/predict
```

Request body:

```json
{
  "study_hours": 5,
  "sleep_hours": 7,
  "attendance": 90
}
```

Example response:

```json
{
  "predicted_score": 84.5
}
```

## Swagger API Documentation

FastAPI automatically creates API documentation.

Start the server and open:

```text
http://127.0.0.1:8000/docs
```

Swagger lets you test the API directly from the browser.

You can:

- View all endpoints
- See required JSON fields
- Send test requests
- Read response examples

Alternative documentation:

```text
http://127.0.0.1:8000/redoc
```

## Postman Testing Examples

### Test GET /

Method:

```text
GET
```

URL:

```text
http://127.0.0.1:8000/
```

### Test POST /predict

Method:

```text
POST
```

URL:

```text
http://127.0.0.1:8000/predict
```

Headers:

```text
Content-Type: application/json
```

Body:

```json
{
  "study_hours": 5,
  "sleep_hours": 7,
  "attendance": 90
}
```

Expected response format:

```json
{
  "predicted_score": 84.5
}
```

## Optional Streamlit Frontend

This project includes a simple colorful Streamlit frontend in:

```text
streamlit_app.py
```

The frontend has:

- A prediction form
- Clear headings for student input values
- A live input summary
- A visual predicted score result
- A FastAPI backend connection check

Start the FastAPI backend first:

```bash
uvicorn app.main:app --reload
```

Open a second terminal and run:

```bash
streamlit run streamlit_app.py
```

Streamlit will open a simple prediction form in your browser.

Frontend URL:

```text
http://127.0.0.1:8501
```

Backend URL:

```text
http://127.0.0.1:8000
```

## Project Workflow

1. `train_model.py` creates a small student dataset.
2. The dataset is saved as `data/student_data.csv`.
3. scikit-learn trains a Linear Regression model.
4. pickle saves the trained model as `model/model.pkl`.
5. FastAPI loads the saved model.
6. A user sends JSON data to `/predict`.
7. Pydantic validates the JSON input.
8. The model predicts the exam score.
9. FastAPI returns the prediction as JSON.

## Error Handling

The API handles common beginner mistakes:

- If `model.pkl` is missing, it tells you to run `python train_model.py`.
- If input values are invalid, Pydantic returns a validation error.
- If prediction fails, the API returns a clear error message.

Validation rules:

- `study_hours` must be greater than 0 and less than or equal to 24
- `sleep_hours` must be greater than 0 and less than or equal to 24
- `attendance` must be between 0 and 100

## Screenshots

Add screenshots after testing.

```text
screenshots/swagger-ui.png
screenshots/postman-get.png
screenshots/postman-post.png
screenshots/streamlit-ui.png
```

## Resume Highlights

This project demonstrates:

- Machine Learning model training
- Model deployment with FastAPI
- REST API development
- JSON request and response handling
- Pydantic validation
- Swagger documentation
- Pickle model serialization
- Optional frontend integration with Streamlit
