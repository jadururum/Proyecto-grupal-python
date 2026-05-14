import streamlit as st
from constantes import DATASETS_INFO
from src.utilidades import cargar_dataset

#selector en el side bar
dataset_elegido = st.sidebar.selectbox(
    "Elegí un dataset",
    options = list(DATASETS_INFO.keys())
)

#   Cargar y guardar en session_state
if "dataset_actual" not in st.session_state or st.session_state["dataset_actual"] != dataset_elegido:
    st.session_state["df"] = cargar_dataset(dataset_elegido)
    st.session_state["dataset_actual"] = dataset_elegido


#Esta es la pagina de Inicio
st.header('Proyecto Análisis de Datasets')
st.subheader("Descripción del proyecto")
with st.container(border=True):
    st.write("Este proyecto fue realizado para la primera parte del Trabajo Integrador 2026 de la materia Seminario de Lenguaje - Python")
    st.write("La finalidad del mismo es aprender y tener un primer encuentro con cómo es hacer un proyecto real en Python usando herramientas y métodos de trabajo similares a los que veremos en un entorno real de trabajo")
st.subheader("Importancia del análisis de datos de biodiversidad")
with st.container(border=True):
    st.write("El análisis de datos de biodiversidad es fundamental para comprender el estado de la naturaleza y tomar decisiones informadas sobre nuestro entorno. Esta práctica permite monitorear y conservar los ecosistemas mediante la identificación de especies en peligro y la protección de hábitats críticos. Transformar estos datos en conocimiento permite a los científicos y conservacionistas pasar de la simple observación a la implementación de acciones sostenibles.")
st.space("small")
st.subheader("Estándar Darwin Core")
with st.container(border=True):
    st.write("El estándar Darwin Core es un conjunto de términos y definiciones normalizados diseñado para compartir información sobre la biodiversidad de manera uniforme y accesible. Se utiliza principalmente en bases de datos y plataformas de ciencia ciudadana para estandarizar variables clave como la ubicación geográfica, la fecha de observación y el nombre científico de las especies, facilitando la integración de datos entre diferentes repositorios e instituciones. Su uso permite que los investigadores y conservacionistas unifiquen grandes volúmenes de información biológica sin problemas de compatibilidad, lo que permite realizar análisis globales, estudios de distribución y modelos ecológicos de manera mucho más eficiente.")