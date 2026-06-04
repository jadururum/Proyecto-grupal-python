import streamlit as st
import pandas as pd
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar

mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

st.header("Ficha de datos")

ocurrencia = st.session_state.get("ocurrencia")

if st.button("Ir a Búsqueda"):
    st.switch_page("pages/03_Busqueda.py")