import streamlit as st
import pandas as pd
from src.utilidades import configurar_sidebar, indicador_sidebar

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Busqueda 


#Ejercicio 2C
"""Como este ejercicio trabaja con un dataset resultante de los ejercicios 
2A y 2B , y estos aun no estan hechos, temporalmente pongo un dataset de ejemplo de implementacion"""
#cargo dataset de ejemplo (provisional)
df_result = pd.read_csv("processed_datasets/airports.csv")

st.header("Búsqueda") #agrego titulo
st.subheader("Resultados de la búsqueda") #agrego un subtitulo
st.write(f"Cantidad de registros encontrados: {len(df_result)}") #muestro la cantidad de registros que contiene el dataset 

columnas_relevantes = ["scientificName", "country", "stateProvince", "eventDate", "recordedBy"] #cargo en una lista, las columnas de interes, seleccionadas por nosotros
df_mostrar = df_result[columnas_relevantes] #guardo en una variable los datos que contienen esas columnas dentro del dataset

st.dataframe(df_mostrar, use_container_width=True) #muestro el dataset con las columnas de interes en la pagina, de forma interactiva

# Acceso al detalle
registro_id = st.selectbox("Selecciona un índice", df_mostrar.index) #se le muestra al usuario los indices de los registros del dataset, y el usuario selecciona el que quiere visualizar.
st.write(df_mostrar.loc[registro_id]) #muestra en la pagina, el  registro seleccionado del dataset