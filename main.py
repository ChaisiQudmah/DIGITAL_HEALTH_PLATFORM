from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load the model and scaler
model = joblib.load("student_alcohol_model.pkl")
scaler = joblib.load("student_alcohol_scaler.pkl")

app = FastAPI()

# Define the expected input format
class Student(BaseModel):
    age: int
    Medu: int
    Fedu: int
    traveltime: int
    studytime: int
    failures: int
    goout: int
    health: int
    absences: int

@app.post("/predict_alcohol_risk/")
def predict_risk(student: Student):
    # Prepare input data
    input_data = np.array([[
        student.age,
        student.Medu,
        student.Fedu,
        student.traveltime,
        student.studytime,
        student.failures,
        student.goout,
        student.health,
        student.absences
    ]])

    # Scale the input
    input_scaled = scaler.transform(input_data)

    # Predict
    prediction = model.predict(input_scaled)[0]
    prob = model.predict_proba(input_scaled)[0][1]

    risk_label = "High Risk" if prediction == 1 else "Low Risk"

    return {
        "alcohol_risk": risk_label,
        "risk_probability": round(prob, 3)
    }
