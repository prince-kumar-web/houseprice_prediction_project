import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("heart (1).csv")
df["Cholesterol"] = df["Cholesterol"].replace(0, df["Cholesterol"].mean())

df = df.drop(df[df["Oldpeak"] > 5].index)
df = df.drop(df[df["RestingBP"]==0].index)
numerical_cols = ["Age", "Cholesterol", "RestingBP", "MaxHR"]  
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
df["Sex"] = df["Sex"].map({"M": 1, "F": 0})
df["ExerciseAngina"] = df["ExerciseAngina"].map({"Y": 1, "N": 0})
df = df.drop(df[df["ST_Slope"].isnull()].index)
df["ST_Slope"] = df["ST_Slope"].map({"Up": 1, "Flat": 0})
df = pd.get_dummies(df, columns=["ChestPainType" , "RestingECG"], drop_first=True)
df=df.astype({ col: int for col in ["ChestPainType_ATA","ChestPainType_NAP","ChestPainType_TA","RestingECG_Normal","RestingECG_ST"]})
df = df.drop(df[df["ST_Slope"].isnull()].index)
x= df.drop(["HeartDisease"],axis="columns")
y = df["HeartDisease"]
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test =train_test_split(x,y,test_size=0.2)
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(x_train,y_train)
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


import pickle

# model save
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# scaler save
with open("scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)



