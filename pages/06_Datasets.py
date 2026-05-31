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

# Ejercicio 5.B 
st.subheader("Exploración detallada de un dataset")

# selecicono un dataset usando las claves de datasets_info(1,2,3)
dataset_elegido = st.selectbox(
    "Seleccionar un dataset para ver detalles",
    list(DATASETS_INFO.keys())
)

if dataset_elegido:
    # Cargo el dataset elegido en un DataFrame
    df = cargar_dataset(dataset_elegido)

    # muestro la lista completa de columnas
    st.markdown("**Columnas del dataset:**")
    st.write(df.columns.tolist())

    # muestro la cantidad total de registros
    st.markdown("**Cantidad de registros:**")
    st.write(len(df))

    # muestro el porcentaje de valores nulos por columna
    st.markdown("**Porcentaje de valores nulos por columna:**")
    porcentaje_nulos = df.isnull().mean() * 100
    st.table(porcentaje_nulos)
