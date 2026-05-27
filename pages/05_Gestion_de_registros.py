import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset
from src.validaciones_individuales import validar_registro
from src.gestion_de_registros import insertar_registro
from constantes import DATASETS_INFO

# Configuración inicial del sidebar
configurar_sidebar()
indicador_sidebar()

st.header("Gestión de registros")

# Obtengo el dataset elegido
clave_dataset = st.session_state.get("dataset_elegido")
if clave_dataset:
    df = cargar_dataset(clave_dataset)
    dataset_actual = DATASETS_INFO[clave_dataset]

    # Formulario para ingresar un nuevo registro
    with st.form("form_nuevo_registro"):
        scientific_name = st.text_input("Scientific Name")
        family = st.text_input("Family")
        order = st.text_input("Order")
        country_code = st.text_input("Country Code")
        event_date = st.text_input("Event Date (YYYY-MM-DD)")
        lat = st.text_input("Latitud (decimalLatitude)")
        lon = st.text_input("Longitud (decimalLongitude)")
        incertidumbre = st.text_input("Coordinate Uncertainty (m)")

        submit = st.form_submit_button("Insertar registro")
    #cuando toque el boton de agregar, guardo en un diccionario los datos para agregar
    if submit:
        nuevo_registro = {
            "scientificName": scientific_name,
            "family": family,
            "order": order,
            "countryCode": country_code,
            "eventDate": event_date,
            "decimalLatitude": lat,
            "decimalLongitude": lon,
            "coordinateUncertaintyInMeters": incertidumbre
        }

        # Validación con funciones de la primera etapa
        if validar_registro(nuevo_registro, dataset_actual):
            try:
                # Inserción usando la función de gestion_de_registros
                insertar_registro(dataset_actual)
                st.success("Registro insertado correctamente.")
            except Exception as e:
                st.error(f"Ocurrió un error al insertar el registro: {e}")
        else:
            st.error("Error en la validación de los datos. Verifique los campos.")
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral.")
