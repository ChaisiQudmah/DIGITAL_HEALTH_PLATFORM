import streamlit as st
import requests

st.title("Digital Health Platform - Patient Data Entry")

# Input fields
name = st.text_input("Name")
age = st.number_input("Age", min_value=0, max_value=120, step=1)
weight = st.number_input("Weight (kg)", min_value=0.0, max_value=300.0, step=0.1)
symptoms = st.text_area("Symptoms")

if st.button("Submit"):
    if name and symptoms:
        data = {
            "name": name,
            "age": age,
            "weight": weight,
            "symptoms": symptoms
        }
        # Send data to FastAPI backend
        response = requests.post("http://127.0.0.1:8000/add_patient/", json=data)
        if response.status_code == 200:
            st.success("Patient data submitted successfully!")
        else:
            st.error("Failed to submit data.")
    else:
        st.warning("Please fill in all required fields.")
