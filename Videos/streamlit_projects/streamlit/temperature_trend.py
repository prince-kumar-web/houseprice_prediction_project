import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("heart (1).csv")
df["Cholesterol"] = df["Cholesterol"].replace(0, df["Cholesterol"].mean())
