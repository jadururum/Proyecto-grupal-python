import streamlit as st
import pandas as pd
import csv 
from constantes import DATASETS_INFO
from src.utilidades import configurar_sidebar, indicador_sidebar, busqueda_por_texto_libre

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Busqueda 

st.header("Búsqueda 🔍")

clave_dataset = st.session_state.get("dataset_elegido")

if clave_dataset:
    dataset_seleccionado = DATASETS_INFO[clave_dataset]

    with open(dataset_seleccionado["PATH"], "r", encoding=dataset_seleccionado["encoding"]) as dataset:
          lector = csv.reader(dataset, delimiter=dataset_seleccionado["separador"])
          columnas = next(lector)

    columna_elegida = st.selectbox("Selecciona la columna donde buscar:", columnas)
    texto_ingresado = st.text_input("Ingresa el valor a buscar: ")

    if st.button("Buscar coincidencias"):
        if texto_ingresado:
            resultados = busqueda_por_texto_libre(dataset_seleccionado, columna_elegida, texto_ingresado) #Llamo a la función creada para el ejercicio
            
            if resultados:
                st.success(f"Se encontraron {len(resultados)} coincidencias.")
                st.dataframe(resultados) # Muestra la tabla de resultados.
            else:
                st.info("No se encontraron registros que coincidan con tu búsqueda.")
        else:
            st.error("Por favor, ingresa un texto antes de buscar.")
else:
    st.warning(" Por favor, selecciona un dataset en el menú lateral.")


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