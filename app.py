import streamlit as st
import numpy as np
import pickle


# Load trained model
try:
    with open("models/model.pkl", "rb") as f:
        model = pickle.load(f)
except Exception as e:
    st.error(f"Error loading model: {e}")

# Title
st.title("🌾 Smart Crop Recommendation System")

st.write("Enter soil and environmental details below:")

# Input fields
N = st.number_input("Nitrogen (N)", min_value=0, value=50)
P = st.number_input("Phosphorus (P)", min_value=0, value=40)
K = st.number_input("Potassium (K)", min_value=0, value=40)
temperature = st.number_input("Temperature (°C)",value=30)
humidity = st.number_input("Humidity (%)",value=30)
ph = st.number_input("pH",value=5)
rainfall = st.number_input("Rainfall (mm)",value=122.2)

# Button for prediction
if st.button("Predict Crop", type="primary"):
    data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    prediction = model.predict(data)

    st.success(f"🌱 Recommended Crop: {prediction[0]}")