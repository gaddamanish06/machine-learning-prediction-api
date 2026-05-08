"""
streamlit_app.py

Beginner-friendly Streamlit frontend for the prediction API.

Streamlit creates a simple web page with input fields.
When the user clicks the Predict button, this frontend sends JSON data
to the FastAPI backend and displays the predicted score.
"""

import streamlit as st
import requests


BACKEND_URL = "http://127.0.0.1:8000"
API_URL = "http://127.0.0.1:8000/predict"


st.set_page_config(
    page_title="Student Score Predictor",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(249, 115, 22, 0.18), transparent 28%),
            linear-gradient(135deg, #f8fafc 0%, #ecfeff 48%, #fef3c7 100%);
    }
    .block-container {
        max-width: 880px;
        padding-top: 2rem;
    }
    .hero {
        background: linear-gradient(135deg, #0f172a 0%, #155e75 55%, #f97316 100%);
        border-radius: 8px;
        padding: 1.5rem;
        color: white;
        margin-bottom: 1rem;
        box-shadow: 0 16px 40px rgba(15, 23, 42, 0.18);
    }
    .main-title {
        font-size: 2.35rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
    }
    .subtitle {
        color: #e0f2fe;
        font-size: 1.02rem;
        margin-bottom: 0;
    }
    .section-heading {
        color: #0f172a;
        font-size: 1.2rem;
        font-weight: 800;
        margin-top: 1.2rem;
        margin-bottom: 0.35rem;
    }
    .section-copy {
        color: #475569;
        font-size: 0.98rem;
        margin-bottom: 0.8rem;
    }
    .info-box {
        background: #ffffff;
        border: 1px solid #bae6fd;
        border-left: 6px solid #0891b2;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #334155;
        box-shadow: 0 10px 30px rgba(8, 145, 178, 0.08);
    }
    .value-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.75rem;
        margin: 1rem 0;
    }
    .value-card {
        background: white;
        border-radius: 8px;
        padding: 0.9rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }
    .value-label {
        color: #64748b;
        font-size: 0.85rem;
        font-weight: 700;
        text-transform: uppercase;
    }
    .value-number {
        color: #0f172a;
        font-size: 1.45rem;
        font-weight: 800;
        margin-top: 0.2rem;
    }
    .result-box {
        background: linear-gradient(135deg, #14b8a6 0%, #2563eb 48%, #7c3aed 100%);
        color: white;
        border-radius: 8px;
        padding: 1.3rem;
        text-align: center;
        margin-top: 1rem;
        box-shadow: 0 16px 38px rgba(37, 99, 235, 0.24);
    }
    .result-score {
        font-size: 2.75rem;
        font-weight: 800;
        margin: 0.2rem 0;
    }
    .small-note {
        color: #475569;
        font-size: 0.9rem;
    }
    div.stButton > button {
        background: linear-gradient(135deg, #f97316 0%, #db2777 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.78rem 1rem;
        font-weight: 800;
        width: 100%;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #ea580c 0%, #be185d 100%);
        color: white;
    }
    @media (max-width: 700px) {
        .value-grid {
            grid-template-columns: 1fr;
        }
        .main-title {
            font-size: 1.8rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <div class="main-title">Student Exam Score Predictor</div>
        <p class="subtitle">Enter learning habits, send them to FastAPI, and view the ML model's predicted score.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


def check_backend_status() -> bool:
    """Check whether the FastAPI backend is running."""
    try:
        response = requests.get(f"{BACKEND_URL}/", timeout=3)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


backend_is_running = check_backend_status()

if backend_is_running:
    st.success("FastAPI backend is connected and ready.")
else:
    st.error("FastAPI backend is not running. Start it with: uvicorn app.main:app --reload")

st.markdown(
    """
    <div class="info-box">
    This form is connected to the FastAPI backend. When you click the button,
    Streamlit sends the values as JSON and displays the predicted exam score.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="section-heading">Student Input Values</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-copy">Use these fields to describe the student before making a prediction.</div>',
    unsafe_allow_html=True,
)

with st.form("prediction_form"):
    st.markdown("#### Study Information")
    study_hours = st.number_input(
        "Study Hours",
        min_value=0.1,
        max_value=24.0,
        value=5.0,
        step=0.5,
        help="How many hours the student studies per day.",
    )

    st.markdown("#### Health and Attendance")
    sleep_hours = st.number_input(
        "Sleep Hours",
        min_value=0.1,
        max_value=24.0,
        value=7.0,
        step=0.5,
        help="How many hours the student sleeps per day.",
    )

    attendance = st.slider(
        "Attendance Percentage",
        min_value=0,
        max_value=100,
        value=90,
        help="Student attendance percentage from 0 to 100.",
    )

    st.markdown(
        f"""
        <div class="value-grid">
            <div class="value-card">
                <div class="value-label">Study Hours</div>
                <div class="value-number">{study_hours}</div>
            </div>
            <div class="value-card">
                <div class="value-label">Sleep Hours</div>
                <div class="value-number">{sleep_hours}</div>
            </div>
            <div class="value-card">
                <div class="value-label">Attendance</div>
                <div class="value-number">{attendance}%</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    submitted = st.form_submit_button("Predict Exam Score")

if submitted:
    student_data = {
        "study_hours": study_hours,
        "sleep_hours": sleep_hours,
        "attendance": attendance,
    }

    try:
        response = requests.post(API_URL, json=student_data, timeout=10)

        if response.status_code == 200:
            result = response.json()
            predicted_score = result["predicted_score"]
            st.markdown(
                f"""
                <div class="result-box">
                    <div>Predicted Exam Score</div>
                    <div class="result-score">{predicted_score}</div>
                    <div>out of 100</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            error_message = response.json().get("detail", "Unknown API error")
            st.error(f"API Error: {error_message}")

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI. Start the API server first.")
    except requests.exceptions.Timeout:
        st.error("The API took too long to respond. Please try again.")
    except Exception as exc:
        st.error(f"Something went wrong: {exc}")

st.markdown(
    '<p class="small-note">Backend URL: http://127.0.0.1:8000 | Prediction endpoint: /predict</p>',
    unsafe_allow_html=True,
)
