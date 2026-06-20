import streamlit as st

from datetime import datetime
from constantes import DATASETS_INFO

# Parte 2- Ejercicio 1.B
def configurar_sidebar():
    """
    Muestra el selector de dataset en el sidebar
    y lo guarda en session_state.
    """
    # Inicializo el session_state si no existe, ya que al abrir la página siempre está seleccionado por defecto el primer dataset.
    if "dataset_elegido" not in st.session_state:
        primer_dataset = list(DATASETS_INFO.keys())[0]
        st.session_state["dataset_elegido"] = primer_dataset
        st.session_state["fecha_hora_seleccion"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    #selector en el side bar
    opciones = {info["nombre"]: clave for clave, info in DATASETS_INFO.items()}
    nombre_elegido = st.sidebar.selectbox(
    "Elegí un dataset",
    options=list(opciones.keys())
)

    dataset_elegido = opciones[nombre_elegido]  # convierte el nombre a la key numérica

    #   Cargar y guardar en session_state
    if dataset_elegido !=st.session_state.get("dataset_elegido"):
        st.session_state["dataset_elegido"] = dataset_elegido
        st.session_state["fecha_hora_seleccion"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Agregado para el ejercicio 1.C

# Parte 2- Ejercicio 1.C
def indicador_sidebar(df):
    """
    Agrega en el sidebar un indicador con la info del dataset seleccionado.
    """
    st.sidebar.markdown("---") 
    st.sidebar.markdown("### Información del Dataset")
    
    if "dataset_elegido" in st.session_state:
        clave = st.session_state["dataset_elegido"]
        nombre = DATASETS_INFO[clave]["nombre"]
        cantidad_registros = len(df)
        fecha_hora = st.session_state.get("fecha_hora_seleccion", "Fecha no disponible")
        
        st.sidebar.write(f"**Nombre del dataset:** {nombre}")
        st.sidebar.write(f"**Cantidad de registros:** {cantidad_registros}")
        st.sidebar.write(f"**Fecha y hora de selección:** {fecha_hora}")
    else:
        st.sidebar.info("No hay dataset seleccionado.")
# Parte 2 - Parte del ejercicio 6.A
def mostrar_sidebar():
    """
     Muestra los links de navegación en el sidebar.
    La página de ficha de datos no se incluye para ocultarla del menú.
    """
    #Ejercicio 6.A (Agrego el paginado)
    st.sidebar.page_link("pages/01_Inicio.py", label="Inicio")
    st.sidebar.page_link("pages/02_Estado.py", label="Estado")
    st.sidebar.page_link("pages/03_Busqueda.py", label="Búsqueda")
    st.sidebar.page_link("pages/04_Visualizacion.py", label="Visualización")
    st.sidebar.page_link("pages/05_Gestion_de_registros.py", label="Gestión de registros")
    st.sidebar.page_link("pages/06_Datasets.py", label="Datasets")
    st.sidebar.divider()