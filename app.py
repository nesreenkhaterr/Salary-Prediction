import streamlit as st
import joblib
from model.predict import inference

meta = joblib.load("model/meta.pkl")

st.title("Salary Prediction")

age = st.number_input("Age", 18, 70, 30)
exp = st.number_input("Years of Experience", 0.0, 40.0, 5.0)
edu_map = {"High School": 0, "Bachelor's": 1, "Master's": 2, "PhD": 3}   # عدّليها حسب الداتا
edu_label = st.selectbox("Education Level", list(edu_map.keys()))
edu = edu_map[edu_label]  
job = st.selectbox("Job Title", meta["job_titles"])
country = st.selectbox("Country", meta["countries"])
senior = st.selectbox("Senior", [0, 1])

if st.button("Predict"):
    salary = inference({
        "Age": age,
        "Years of Experience": exp,
        "Education Level": edu,
        "Job Title": job,
        "Country": country,
        "Senior": senior,
    })
    st.success(f"Expected salary: {salary:,.0f}")