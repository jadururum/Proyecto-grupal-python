import streamlit as st
import pandas as pd
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar
import folium
from streamlit_folium import st_folium

mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

st.header("📝Ficha de datos")

ocurrencia = st.session_state.get("ocurrencia")

if st.button("Ir a Búsqueda"):
    st.switch_page("pages/02_Busqueda.py")

df = st.session_state.get("resultados_mapa") # obtengo el dataset filtrado de la variable de sesión
if df is not None and not df.empty:
    df_valido = df.dropna(subset=["decimalLatitude", "decimalLongitude "]) # elimino filas con coordenadas faltantes
    excluidos = len(df) - len(df_valido) # cuento cuántas filas fueron excluidas
    
    criterios = st.selectbox("Colorear por: ",["scientificName", "countryCode"])
    
    mapa = folium.Map(location=[-34, -64], zoom_start=4) # creo el mapa centrado en Sudamérica
    
    for _, fila in df_valido.iterrows():
        folium.CircleMarker(
            location=[fila["decimalLatitude"], fila["decimalLongitude "]],
            radius=5,
            popup = str(fila[criterios])
        ).add_to(mapa)
        
    st_folium(mapa, width=700)
    st.write(f"Se han excluido {excluidos} registros sin coordenadas válidas.")