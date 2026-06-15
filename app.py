import streamlit as st
import joblib
import numpy as np

model = joblib.load('best_model.pkl')
scaler = joblib.load('scaler.pkl')

st.title("cardiovascular Disease Prediction")

age = st.number_input("Age (years)",18,100)
gender = st.selectbox("Gender",["Female","Male"])
height = st.number_input("height(cm)",100,250)
weight = st.number_input("weight(kg)",20,200)
ap_hi = st.number_input("Systolic BP",80,250)
ap_lo = st.number_input("Diastolic BP",40,150)
cholesterol = st.selectbox("cholesterol",[1,2,3])
gluc =  st.selectbox("gluc",[1,2,3])
smoke = st.selectbox("smoke",[0,1])
alco =  st.selectbox("alco",[0,1])
active = st.selectbox("Physical activity",[0,1])
gender_num = 1 if gender == "Male" else 0
bmi = round(weight / ((height/100)**2),2)
pulse_pressure = ap_hi - ap_lo

if age < 30:
    age_group = 0
elif age<40:
    age_group = 1
elif age<50:
    age_group = 2
elif age<60:
    age_group = 3
else:
    age_group = 4

features = np.array([[age,gender_num,height,weight,bmi,ap_hi,ap_lo,pulse_pressure,cholesterol,gluc,smoke,alco,active,age_group]])
features_scaled = scaler.transform(features)
if st.button("predict"):
    prediction = model.predict(features_scaled)[0]
    if prediction == 1:
        st.error("High Risk of Cardiovascular Disease")
    else:
        st.success("low Risk of Cardiovascular Disease")
                 