import streamlit as st
import pickle
import numpy as np

# Page configuration
st.set_page_config(page_title="Rainfall Prediction", layout="centered")

# Custom CSS for styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Roboto', sans-serif;
    }

    .stApp {
       background-image: url("https://images.unsplash.com/photo-1527766833261-b09c3163a791?auto=format&fit=crop&w=1350&q=80");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        color: #ffffff;
    }

    .stTitle {
        text-align: center;
        font-size: 4em;
        font-weight: bold;
        margin-bottom: 20px;
        color: #ffffff;
        text-shadow: 2px 2px 4px #000000;
    }

    .stNumberInput label {
        font-size: 2.8em;
        color: #ffffff;
    }

    .stNumberInput input {
        background-color: #f0f0f0;
        border-radius: 8px;
        padding: 8px;
    }

    .stSubheader {
        font-size: 2.8em;
        font-weight: bold;
        color: #00ffcc;
        text-align: center;
        margin-top: 30px;
    }
    .stButton{
    color:black;
    font-color:white;
    text-align:center;
    font-size:2.5em;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown('<div class="stTitle">🌧️ Rainfall Prediction</div>', unsafe_allow_html=True)

# Load model
with open("rainfall_model.pkl", "rb") as f:
    model=pickle.load(f)

# Input fields
temperature = st.number_input("Temperature (°C)", 0.0, 35.0, 27.0)
humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)

# Prediction button
if st.button("Predict Rainfall"):
    input_data = np.array([[temperature, humidity]])
    prediction = model.predict(input_data)[0]
    st.markdown(f'<div class="stSubheader">Predicted Rainfall: {prediction:.2f} mm</div>', unsafe_allow_html=True)
