import streamlit as st
import pickle
import pandas as pd
import numpy as np

## load model and scaler

model = pickle.load(open(r"C:\Users\princ\Videos\streamlit_projects\streamlit\movie_recommend_project\model\model.pkl", "rb"))
scaler = pickle.load(open(r"C:\Users\princ\Videos\streamlit_projects\streamlit\movie_recommend_project\model\scaler.pkl","rb"))
def set_background_image(url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}

        /* Main container card (MOST IMPORTANT FIX) */
        .block-container {{
            background-color: rgba(0, 0, 0, 0.65);
            padding: 2rem;
            border-radius: 15px;
        }}

        /* Make all labels visible */
        label, p, span {{
            color: white !important;
            font-weight: 500;
        }}

        /* Input boxes clearly visible */
        input, textarea {{
            background-color: white !important;
            color: black !important;
            border-radius: 8px !important;
        }}

        /* Selectbox fix */
        div[data-baseweb="select"] > div {{
            background-color: white !important;
            color: black !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
set_background_image("https://images.unsplash.com/photo-1520250497591-112f2f40a3f4")

st.title(" Prince House Price Prediction Site")


Overall_Qual = st.number_input("Overall Qual", min_value=1, max_value=10, value=5)

Gr_Liv_Area = st.number_input("Gr Liv Area (sq ft)", min_value=300, max_value=6000)

Garage_Cars = st.number_input("Garage Cars", min_value=0, max_value=5, value=1)

Garage_Area = st.number_input("Garage Area (sq ft)", min_value=0, max_value=1500)

Total_Bsmt_SF = st.number_input("Total Basement SF", min_value=0, max_value=3000)

First_Flr_SF = st.number_input("1st Floor SF", min_value=300, max_value=3000)

Full_Bath = st.number_input("Full Bathrooms", min_value=0, max_value=4)

Year_Built = st.number_input("Year Built", min_value=1870, max_value=2024)

Year_Remod = st.number_input("Year Remod/Add", min_value=1950, max_value=2024)

BsmtFin_SF_1 = st.number_input("Finished Basement SF 1", min_value=0, max_value=2500)

Lot_Area = st.number_input("Lot Area (sq ft)", min_value=1000, max_value=150000)

Lot_Frontage = st.number_input("Lot Frontage (ft)", min_value=0, max_value=200)



exposure_options = ["Av", "Gd", "Mn", "No"]
exposure_selected = st.selectbox("Basement Exposure", exposure_options)

Exposure_Av = 1 if exposure_selected == "Av" else 0
Bsmt_Exposure_Gd = 1 if exposure_selected == "Gd" else 0
Bsmt_Exposure_Mn = 1 if exposure_selected == "Mn" else 0
Bsmt_Exposure_No = 1 if exposure_selected == "No" else 0

sale_options = ["Abnorml", "AdjLand", "Alloca", "Family", "Normal", "Partial"]
sale_selected = st.selectbox("Sale Condition", sale_options)

Sale_Abnorml = 1 if sale_selected == "Abnorml" else 0
Sale_AdjLand = 1 if sale_selected == "AdjLand" else 0
Sale_Alloca = 1 if sale_selected == "Alloca" else 0
Sale_Family = 1 if sale_selected == "Family" else 0
Sale_Normal = 1 if sale_selected == "Normal" else 0
Sale_Partial = 1 if sale_selected == "Partial" else 0


final_input = np.array([[
    Overall_Qual, Gr_Liv_Area, Garage_Cars, Garage_Area,
    Total_Bsmt_SF, First_Flr_SF, Full_Bath, Year_Built,
    Year_Remod, BsmtFin_SF_1, Lot_Area, Lot_Frontage,
    
    Exposure_Av, Bsmt_Exposure_Gd, Bsmt_Exposure_Mn, Bsmt_Exposure_No,
    Sale_Abnorml, Sale_AdjLand, Sale_Alloca, Sale_Family,
    Sale_Normal, Sale_Partial
]])

if st.button("Predict Price"):
    scaled = scaler.transform(final_input)
    pred = model.predict(scaled)[0]
#    ✅ 2. Future workflow (yaad rakhna)

# Jab bhi code change karo: # 
# # git add .
# git commit -m "your message"
# git push

