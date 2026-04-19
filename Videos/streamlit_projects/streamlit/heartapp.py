import streamlit as st
import pickle
import pandas as pd
import numpy as np
# Load model and scaler

model = pickle.load(open(r"C:\Users\princ\Videos\streamlit_projects\streamlit\model.pkl", "rb"))
scaler = pickle.load(open(r"C:\Users\princ\Videos\streamlit_projects\streamlit\scaler.pkl", "rb"))

st.title("Heart Disease Prediction")
def set_background_image(url):
      st.markdown (
          f"""
           <style>
           .stApp {{
              background-image: url("{url}");
               background-size: cover;
               background-position: center;
                background-repeat: no-repeat;
                  background-attachment: fixed;
          }}
             </style>
           """,
          unsafe_allow_html=True
        )
set_background_image("https://i.ibb.co/7W3XkLz/red-heart-background.jpg")
# User Inputs

age = st.number_input("Age", min_value=1)
sex = st.selectbox("Sex", ["M", "F"])
chol = st.number_input("Cholesterol", min_value=1)
fb = st.selectbox("FastingBS", [0, 1])
mr = st.number_input("MaxHR", min_value=1)
ea = st.selectbox("ExerciseAngina", ["Y", "N"])
op = st.number_input("Oldpeak", min_value=0.0, step=0.1)
ss = st.selectbox("ST_Slope", ["Up", "Flat"])
ct_ata = st.selectbox("ChestPainType_ATA", [0, 1])
ct_nap = st.selectbox("ChestPainType_NAP", [0, 1])
ct_ta = st.selectbox("ChestPainType_TA", [0, 1])
rec_normal = st.selectbox("RestingECG_Normal", [0, 1])
rec_st = st.selectbox("RestingECG_ST", [0, 1])


# Prediction

if st.button("Predict"):
    # Convert categorical inputs
    sex_val = 1 if sex == "M" else 0
    ea_val = 1 if ea == "Y" else 0
    ss_val = 1 if ss == "Up" else 0  

    # Prepare input dict
    data_dict = {
        "Age": age,
        "Sex": sex_val,
        "Cholesterol": chol,
        "FastingBS": fb,
        "RestingBP": 120,  # default
        "MaxHR": mr,
        "ExerciseAngina": ea_val,
        "Oldpeak": op,
        "ST_Slope": ss_val,
        "ChestPainType_NAP": ct_nap,
        "ChestPainType_TA": ct_ta,
        "RestingECG_ST": rec_st
    }

    data_df = pd.DataFrame([data_dict])

    # Align columns to model
    trained_columns = model.feature_names_in_
    for col in trained_columns:
        if col not in data_df.columns:
            data_df[col] = 0
    data_df = data_df[trained_columns]

    # Scale only the columns the scaler knows
    numerical_cols = ["Age", "Cholesterol", "RestingBP", "MaxHR"]
    data_df[numerical_cols] = scaler.transform(data_df[numerical_cols])

    # Predict
    result = model.predict(data_df)

    if result[0] == 1:
        st.error("⚠ High Risk of Heart Disease")
    else:
        st.success("✅ No Heart Disease Risk")