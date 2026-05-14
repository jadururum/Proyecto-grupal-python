import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Visualizacion (SIN IMPLEMENTAR)
st.header('Visualización')
st.subheader('Esta pagina va a mostrar una pantalla de visualización de los dataset')
st.write('Lorem ipsum...')