import streamlit as st
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Load dataset
california = fetch_california_housing(as_frame=True)
df = california.frame

# Train simple model (Linear Regression for demo)
X = df.drop("MedHouseVal", axis=1)
y = df["MedHouseVal"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

# Streamlit app
st.title("🏡 Bay Area Housing Price Predictor")

st.write("Enter housing details to predict median house value.")

# User inputs
MedInc = st.slider("Median Income (10k$)", 0.5, 15.0, 5.0)
HouseAge = st.slider("House Age", 1, 50, 20)
AveRooms = st.slider("Average Rooms", 1.0, 10.0, 5.0)
AveBedrms = st.slider("Average Bedrooms", 0.5, 5.0, 1.0)
Population = st.slider("Population", 100, 5000, 1000)
AveOccup = st.slider("Average Occupancy", 1.0, 5.0, 3.0)
Latitude = st.slider("Latitude", 32.0, 42.0, 37.0)
Longitude = st.slider("Longitude", -124.0, -114.0, -122.0)

# Arrange input into array
input_data = np.array([[MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]])

# Prediction
prediction = model.predict(input_data)[0]

st.subheader(f"Predicted Median House Value: **${prediction*100000:,.0f}**")
