
import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Prediction System")

st.write(
    "Enter student details below to predict academic performance."
)

# Input fields
study_hours = st.number_input(
    "Daily Study Hours", min_value=0.0, max_value=24.0, value=5.0
)

attendance = st.slider(
    "Attendance Percentage", 0, 100, 75
)

previous_marks = st.number_input(
    "Previous Exam Marks", min_value=0, max_value=100, value=60
)

sleep_hours = st.number_input(
    "Daily Sleep Hours", min_value=0.0, max_value=24.0, value=7.0
)

assignments = st.number_input(
    "Assignments Completed", min_value=0, max_value=10, value=7
)

# Prediction button
if st.button("Predict Student Performance"):

    input_data = pd.DataFrame([{
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_marks": previous_marks,
        "sleep_hours": sleep_hours,
        "assignments_completed": assignments
    }])

    prediction = model.predict(input_data)[0]

    prediction = max(0, min(100, prediction))

    st.success(f"Predicted Final Marks: {prediction:.2f}")

    if prediction >= 75:
        st.write("Performance Category: Excellent 🌟")
    elif prediction >= 60:
        st.write("Performance Category: Good 👍")
    elif prediction >= 40:
        st.write("Performance Category: Average 📚")
    else:
        st.write("Performance Category: Needs Improvement")

