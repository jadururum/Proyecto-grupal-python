import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.visualizacion import cantidad_de_localidades, nivel_taxonomico, grafico_registros_anual, datos_completitud 
from pathlib import Path
from src.utilidades import configurar_sidebar, indicador_sidebar,cargar_dataset, obtener_datasets, calcular_metricas, crear_grafico, mostrar_sidebar
from constantes import DATASETS_INFO


mostrar_sidebar()
configurar_sidebar()

clave_dataset = st.session_state.get("dataset_elegido")
df = cargar_dataset(clave_dataset)

indicador_sidebar(df)

st.header("Visualización")

# obtengo el dataset elegido en el sidebar y llamo a las funcion creadas 

if clave_dataset:

    config_dataset = DATASETS_INFO[clave_dataset]

    # Ejercicio 3A
    cantidad_de_localidades(df)

    # Ejercicio 3B
    grafico_registros_anual(df)
    
    # Ejercicio 3C
    nivel_taxonomico(df)

    # Ejercicio 3.D (Parte 2)  
    datos_completitud(config_dataset)
    
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral.")


#Ejercicio 3.E Parte 2

resultados = []
info = DATASETS_INFO[clave_dataset]
try:
        #guardo el dataset, calculo sus metricas y lo guardo en la lista de resultados
    df = cargar_dataset(clave_dataset)
    metricas = calcular_metricas(df, info)
    resultados.append({"dataset":info["nombre"],**metricas})

except Exception as e:

    st.error(f"Error en {info['nombre']}")
    st.exception(e)

st.title("Grafica del dataset 📊")
st.write("Dataset seleccionado:")

st.write("-", info["nombre"])

#genero el dataframe para mostrar
df_mostrar = pd.DataFrame(resultados)
fig = crear_grafico(df_mostrar)
st.pyplot(fig)
st.dataframe(df_mostrar)