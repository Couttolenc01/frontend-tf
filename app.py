import streamlit as st
import requests
import json
import numpy as np

# URL de tu backend en Render
API_URL = "https://backend-tf-fa8y.onrender.com/v1/models/linear-model:predict"

st.set_page_config(page_title="Modelo Lineal", layout="centered")
st.title("Cliente TensorFlow en la Nube")

data_input = st.text_input('Escribe números (ej: 1.0, 5.0)', '1.0, 5.0')
btnPredict = st.button('Predecir')

if btnPredict:
    try:
        numeros = [float(n.strip()) for n in data_input.split(',')]
        instancias = [[num] for num in numeros]
        data = {'instances': instancias}

        with st.spinner("Consultando modelo..."):
            response = requests.post(API_URL, json=data)
            response.raise_for_status()

        st.success("¡Predicción exitosa!")
        predicciones = response.json().get('predictions', [])

        for i, pred in enumerate(predicciones):
            st.write(f"Entrada: {instancias[i][0]} -> Salida: {pred[0]:.4f}")

    except Exception as e:
        st.error(f"Error: {e}")
