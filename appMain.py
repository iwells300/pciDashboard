import streamlit as st
import pandas as pd


st.title("Proyecto prueba")
st.write("¡Hola, Streamlit!")

nombre = st.text_input("Ingresa tu nombre")
if st.button("Saludar"):
    st.success(f"Hola {nombre}, bienvenido!")
