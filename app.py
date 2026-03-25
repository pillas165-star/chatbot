import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Title
st.title("🌾 Crop Yield Prediction App")

# Sample dataset (Rainfall vs Yield)
# Rainfall in mm, Yield in tons per hectare
data = {
    'Rainfall': [500, 600, 700, 800, 900, 1000, 1100, 1200],
    'Yield':    [2.5, 3.0, 3.8, 4.5, 5.2, 6.0, 6.5, 7.0]
}

df = pd.DataFrame(data)

# Train model
X = df[['Rainfall']]
y = df['Yield']

model = LinearRegression()
model.fit(X, y)

# User input
rainfall = st.number_input("Enter Average Rainfall (mm):", min_value=0.0)

# Prediction
if st.button("Predict Yield"):
    prediction = model.predict([[rainfall]])
    st.success(f"🌱 Predicted Crop Yield: {prediction[0]:.2f} tons per hectare")