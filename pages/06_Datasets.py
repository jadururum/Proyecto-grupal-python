import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset, obtener_info_datasets
from constantes import DATASETS_INFO
# Configuración inicial del sidebar
configurar_sidebar()
indicador_sidebar()

st.header("Datasets")

#Ejercicio 5.A - Parte 2
st.subheader("Información de los datasets disponibles") # Agrego título
df_info = obtener_info_datasets()
st.table(df_info)
