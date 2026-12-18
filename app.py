
import streamlit as st
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("trained_model.sav", "rb"))

# Page configuration
st.set_page_config(
    page_title="Wine Quality Prediction",
    page_icon="🍷"
)

# Title
st.title("🍷 Wine Quality Prediction")
st.write("Predict whether wine quality is Low or High.")

st.subheader("Enter Wine Characteristics")

# Input fields
fixed_acidity = st.number_input("Fixed Acidity", value=7.2)
volatile_acidity = st.number_input("Volatile Acidity", value=0.39)
citric_acid = st.number_input("Citric Acid", value=0.44)
residual_sugar = st.number_input("Residual Sugar", value=2.6)
chlorides = st.number_input("Chlorides", value=0.066)
free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide", value=22.0)
total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide", value=48.0)
density = st.number_input("Density", value=0.99494)
ph = st.number_input("pH", value=3.3)
sulphates = st.number_input("Sulphates", value=0.84)
alcohol = st.number_input("Alcohol", value=11.5)

# Prediction
if st.button("Predict Wine Quality"):

    input_data = pd.DataFrame([[
        fixed_acidity,
        volatile_acidity,
        citric_acid,
        residual_sugar,
        chlorides,
        free_sulfur_dioxide,
        total_sulfur_dioxide,
        density,
        ph,
        sulphates,
        alcohol
    ]], columns=[
        'fixed acidity',
        'volatile acidity',
        'citric acid',
        'residual sugar',
        'chlorides',
        'free sulfur dioxide',
        'total sulfur dioxide',
        'density',
        'pH',
        'sulphates',
        'alcohol'
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 0:
        st.error("Wine Quality: Low")
    else:
        st.success("Wine Quality: High")
