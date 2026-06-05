import streamlit as st
import pandas as pd
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar, cargar_dataset, busqueda_por_texto_libre, filtrar_dataframe
import folium
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

clave_dataset = st.session_state.get("dataset_elegido")

filtros = st.session_state.get("filtros_busqueda")
texto = st.session_state.get("texto_busqueda")
columna = st.session_state.get("columna_busqueda")

df = cargar_dataset(clave_dataset)
resultados = busqueda_por_texto_libre(df, columna, texto)
df_filtrado = filtrar_dataframe(resultados, filtros)

# mover funciones
def detectar_coordenadas(df):
    col_lat = "decimalLatitude" if "decimalLatitude" in df.columns else "latitudeDecimal"
    col_lon = "decimalLongitude" if "decimalLongitude" in df.columns else "longitudeDecimal"
    return col_lat, col_lon

def generar_mapa_colores(df_valido, criterios):
    valores_unicos = df_valido[criterios].dropna().unique()
    colores_mapa = plt.cm.get_cmap("tab20", len(valores_unicos))
    mapa_colores = {}
    for i, valor in enumerate(valores_unicos):
        color_hex = mcolors.to_hex(colores_mapa(i))
        mapa_colores[valor] = color_hex
    return mapa_colores

st.header("📝Ficha de datos")

if st.button("Ir a Búsqueda"):
    st.switch_page("pages/03_Busqueda.py")


if df_filtrado is not None and not df_filtrado.empty:
    
    # Selector de criterio
    columnas_posibles = ["scientificName", "countryCode", "country", "stateProvince", "family"]
    opciones_color = [col for col in columnas_posibles if col in df_filtrado.columns]
    criterios = st.selectbox("Colorear puntos según:", opciones_color)
    
    col_lat, col_lon = detectar_coordenadas(df_filtrado)
    
    # Filtro de coordenadas inválidas
    df_valido = df_filtrado.dropna(subset=[col_lat, col_lon])
    excluidos = len(df) - len(df_valido)
        
    mapa_colores = generar_mapa_colores(df_valido, criterios)
        
    with st.expander("Mostrar nombres"):
        for valor, color in mapa_colores.items():
            st.markdown(f'<span style="color:{color}">⬤</span> {valor}',unsafe_allow_html=True)
    
    mapa = folium.Map(location=[-34, -64], zoom_start=4)
    
    for _, fila in df_valido.iterrows():
        valor = str(fila[criterios])
        color_fila = mapa_colores.get(valor, "#FF0000")
        folium.CircleMarker(
            location=[fila[col_lat], fila[col_lon]],
            radius=5,
            color=color_fila,
            fill_color=color_fila,
            fill_opacity=0.7,
            popup=valor
        ).add_to(mapa)
    
    st_folium(mapa, width=700)
    
    if excluidos > 0:
        st.warning(f"Se excluyeron {excluidos} registros sin coordenadas válidas.")
    
   
