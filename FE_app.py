import streamlit as st
import requests

st.set_page_config(page_title="Alcohol Risk Predictor", layout="centered")
st.title("🍷 Student Alcohol Risk Prediction")

st.markdown("Enter student details below to check their alcohol consumption risk.")

# Input form
with st.form("risk_form"):
    age = st.number_input("Age", min_value=10, max_value=30, value=18)
    Medu = st.selectbox("Mother's Education (0=none to 4=higher)", range(5))
    Fedu = st.selectbox("Father's Education (0=none to 4=higher)", range(5))
    traveltime = st.selectbox("Travel Time (1=short <15min to 4=>1hr)", range(1, 5))
    studytime = st.selectbox("Study Time (1=low to 4=high)", range(1, 5))
    failures = st.selectbox("Past Class Failures", range(5))
    goout = st.slider("Going Out (1=rare to 5=frequent)", 1, 5)
    health = st.slider("Health Status (1=poor to 5=excellent)", 1, 5)
    absences = st.number_input("Absences", min_value=0, max_value=100, value=3)

    submitted = st.form_submit_button("Predict Risk")

# When form is submitted
if submitted:
    data = {
        "age": age,
        "Medu": Medu,
        "Fedu": Fedu,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "goout": goout,
        "health": health,
        "absences": absences
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict_alcohol_risk/", json=data)
        result = response.json()

        st.success(f"🧪 **Risk Level**: {result['alcohol_risk']}")
        st.info(f"📊 **Probability**: {result['risk_probability']:.2f}")

    except Exception as e:
        st.error("Failed to connect to the backend API.")
        st.exception(e)
