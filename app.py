import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠"
)

st.title("🏠 House Price Prediction")
st.write("Enter house details to predict its estimated price.")

area = st.number_input(
    "Area (sq. ft.)",
    min_value=500,
    max_value=5000,
    value=1500
)

bedrooms = st.slider("Bedrooms", 1, 6, 3)

bathrooms = st.slider("Bathrooms", 1, 4, 2)

age = st.slider("House Age (Years)", 0, 40, 5)

location = st.selectbox(
    "Location",
    ["Urban", "Suburban", "Rural"]
)

if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Age": [age],
        "Location": [location]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated House Price: ₹{prediction[0]:,.2f}"
    )