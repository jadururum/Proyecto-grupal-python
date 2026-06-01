import streamlit as st
import pandas as pd
from src.utilidades import configurar_sidebar, indicador_sidebar

configurar_sidebar()
indicador_sidebar()

st.header("Ficha de datos")

ocurrencias = st.session_state.get("ocurrencias")
df_ocurrencias = pd.DataFrame(ocurrencias)

if st.button("Ir a Búsqueda"):
    st.switch_page("pages/02_Busqueda.py")