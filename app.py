
import streamlit as st
import pandas as pd
import joblib


best_regression_model = joblib.load("best_regression_model.pkl")
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Prediction")
st.write("Enter student details to predict the final grade (G3).")

st.divider()

# PERSONAL INFORMATION
st.subheader("1. Personal Information")

col1, col2, col3 = st.columns(3)

with col1:
    school = st.selectbox("School", ["GP", "MS"])
    sex = st.selectbox("Gender", ["F", "M"])
    age = st.number_input("Age", 15, 22, 17)

with col2:
    address = st.selectbox("Address", ["U", "R"])
    famsize = st.selectbox("Family Size", ["GT3", "LE3"])
    Pstatus = st.selectbox("Parent Status", ["T", "A"])

with col3:
    Medu = st.selectbox("Mother's Education", [0, 1, 2, 3, 4])
    Fedu = st.selectbox("Father's Education", [0, 1, 2, 3, 4])
    guardian = st.selectbox("Guardian", ["mother", "father", "other"])

st.divider()

# FAMILY INFORMATION
st.subheader("2. Family Information")

col1, col2, col3 = st.columns(3)

with col1:
    Mjob = st.selectbox("Mother's Job",
                        ["teacher", "health", "services", "at_home", "other"])
    Fjob = st.selectbox("Father's Job",
                        ["teacher", "health", "services", "at_home", "other"])

with col2:
    reason = st.selectbox("Reason for Choosing School",
                          ["home", "reputation", "course", "other"])
    famrel = st.selectbox("Family Relationship", [1, 2, 3, 4, 5])

with col3:
    schoolsup = st.selectbox("School Support", ["yes", "no"])
    famsup = st.selectbox("Family Support", ["yes", "no"])

st.divider()

# STUDENT ACTIVITIES
st.subheader("3. Student Activities")

col1, col2, col3 = st.columns(3)

with col1:
    paid = st.selectbox("Extra Paid Classes", ["yes", "no"])
    activities = st.selectbox("Extra Activities", ["yes", "no"])
    nursery = st.selectbox("Attended Nursery", ["yes", "no"])

with col2:
    higher = st.selectbox("Wants Higher Education", ["yes", "no"])
    internet = st.selectbox("Internet Access", ["yes", "no"])
    romantic = st.selectbox("In a Relationship", ["yes", "no"])

with col3:
    traveltime = st.selectbox("Travel Time", [1, 2, 3, 4])
    studytime = st.selectbox("Study Time", [1, 2, 3, 4])
    failures = st.selectbox("Past Class Failures", [0, 1, 2, 3])

st.divider()

# LIFESTYLE INFORMATION
st.subheader("4. Lifestyle Information")

col1, col2, col3 = st.columns(3)

with col1:
    freetime = st.selectbox("Free Time", [1, 2, 3, 4, 5])
    goout = st.selectbox("Going Out", [1, 2, 3, 4, 5])
    Dalc = st.selectbox("Workday Alcohol Consumption", [1, 2, 3, 4, 5])

with col2:
    Walc = st.selectbox("Weekend Alcohol Consumption", [1, 2, 3, 4, 5])
    health = st.selectbox("Health Status", [1, 2, 3, 4, 5])
    absences = st.number_input("Number of Absences", 0, 100, 0)

with col3:
    G1 = st.number_input("First Period Grade (G1)", 0, 20, 10)
    G2 = st.number_input("Second Period Grade (G2)", 0, 20, 10)

st.divider()

# PREDICTION
if st.button("Predict Final Grade", type="primary", use_container_width=True):

    input_data = pd.DataFrame([{
        "school": school,
        "sex": sex,
        "age": age,
        "address": address,
        "famsize": famsize,
        "Pstatus": Pstatus,
        "Medu": Medu,
        "Fedu": Fedu,
        "Mjob": Mjob,
        "Fjob": Fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": Dalc,
        "Walc": Walc,
        "health": health,
        "absences": absences,
        "G1": G1,
        "G2": G2
    }])

    try:
        prediction = best_regression_model.predict(input_data)

        st.success("Prediction Completed!")

        st.subheader("Predicted Final Grade (G3)")
        st.metric("Final Grade", f"{float(prediction[0]):.2f} / 20")

    except Exception as e:
        st.error(f"Prediction Error: {e}")