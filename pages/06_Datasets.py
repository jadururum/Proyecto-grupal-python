import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset, obtener_info_datasets, mostrar_sidebar,obtener_datasets, calcular_metricas
from constantes import DATASETS_INFO
from pathlib import Path
import pandas as pd
# Configuración inicial del sidebar

mostrar_sidebar()
configurar_sidebar()

clave=st.session_state.get("dataset_elegido")
df=cargar_dataset(clave)

indicador_sidebar(df)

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

#Ejercicio 5.C
st.header("Comparativa de Datasets")

datasets = obtener_datasets()
resultados = []

for dataset in datasets:

    if not dataset["path"].exists():
        continue

    try:
        df = pd.read_csv(dataset["path"],sep=dataset["info"]["separador"],encoding=dataset["info"]["encoding"])
        metricas = calcular_metricas(df,dataset["info"])
        resultados.append({"dataset": dataset["nombre"],"tipo": dataset["tipo"],**metricas})

    except Exception as e:
        st.error(f"Error en {dataset['nombre']} ({dataset['tipo']})")
        st.exception(e)

df_resumen = pd.DataFrame(resultados)

df_mostrar = df_resumen.rename(columns={
    "dataset": "Dataset",
    "tipo": "Versión",
    "registros": "Registros",
    "coord_validas": "% Coord. válidas",
    "fecha_valida": "% Fechas válidas",
    "campos_completos": "% Campos completos"
})

st.dataframe(df_mostrar,use_container_width=True)

#ejercicio 5D
# Carpeta donde están los archivos de documentación
DOCS_PATH = Path("documentation")

st.subheader("Documentación en formato Markdown")

# muestro  todos los archivos .md disponibles
archivos_md = list(DOCS_PATH.glob("*.md"))
#si hay archivos md
if archivos_md:
    # Selector para elegir un archivo
    archivo_elegido = st.selectbox(
        "Seleccionar documento",
        archivos_md
    )

    # muestro el contenido del archivo elegido
    if archivo_elegido:
        with open(archivo_elegido, "r", encoding="utf-8") as f:
            contenido = f.read()
        st.markdown(contenido)
else:
    st.warning("No se encontraron archivos Markdown en la carpeta documentation.")
