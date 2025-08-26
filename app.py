import streamlit as st
import pandas as pd
import joblib

model = joblib.load("iris_model.pkl")

st.set_page_config(page_title="🌸 Iris Flower Classifier", layout="centered")

st.title("🌸 Iris Flower Classification App")
st.write("Predict the species of an Iris flower using a trained Random Forest model.")

sepal_length = st.number_input("Sepal Length (cm)", 0.0, 10.0, 5.1)
sepal_width = st.number_input("Sepal Width (cm)", 0.0, 10.0, 3.5)
petal_length = st.number_input("Petal Length (cm)", 0.0, 10.0, 1.4)
petal_width = st.number_input("Petal Width (cm)", 0.0, 10.0, 0.2)

if st.button("🔮 Predict"):
    input_data = pd.DataFrame(
        [[sepal_length, sepal_width, petal_length, petal_width]],
        columns=["sepal_length", "sepal_width", "petal_length", "petal_width"]
    )
    prediction = model.predict(input_data)[0]

    st.success(f"🌿 Predicted Species: **{prediction}**")
