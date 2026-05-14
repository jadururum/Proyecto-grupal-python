import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Busqueda (SIN IMPLEMENTAR)
st.header('Busqueda')
st.subheader('Esta pagina va a mostrar una pantalla de busqueda para los dataset')
st.write('Lorem ipsum...')