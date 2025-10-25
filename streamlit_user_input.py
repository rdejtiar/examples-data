import streamlit as st

# Título de la aplicación
st.title("Formulario de Usuario")

# Solicitar el nombre del usuario
nombre = st.text_input("¿Cuál es tu nombre?")

# Solicitar la edad del usuario
edad = st.number_input("¿Cuál es tu edad?", min_value=0, max_value=120, step=1)

# Mostrar la información ingresada
if nombre and edad > 0:
    st.success(f"Hola {nombre}, tienes {edad} años.")
elif nombre:
    st.info("Por favor, ingresa tu edad.")
elif edad > 0:
    st.info("Por favor, ingresa tu nombre.")
