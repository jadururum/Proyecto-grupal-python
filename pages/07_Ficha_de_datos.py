import streamlit as st
import pandas as pd
from constantes import DATASETS_INFO
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar, cargar_dataset, busqueda_por_texto_libre, filtrar_dataframe
import folium
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

# Configuracion
mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

# Sesión
clave_dataset = st.session_state.get("dataset_elegido")
filtros = st.session_state.get("filtros_busqueda")
texto = st.session_state.get("texto_busqueda")
columna = st.session_state.get("columna_busqueda")

# Carga y Filtrado de Datos
df = cargar_dataset(clave_dataset)
resultados = busqueda_por_texto_libre(df, columna, texto)
df_filtrado = filtrar_dataframe(resultados, filtros)

# Funciones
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

# Pagina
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
    
    # Construccion del mapa
    mapa = folium.Map(location=[-34, -64], zoom_start=4)
    
    for idx, fila in df_valido.iterrows():  
        valor = str(fila[criterios])
        color_fila = mapa_colores.get(valor, "#FF0000")
        folium.CircleMarker(
            location=[fila[col_lat], fila[col_lon]],
            radius=5,
            color=color_fila,
            fill_color=color_fila,
            fill_opacity=0.7,
            popup=str(idx)  # <-- EL POPUP DEBE SER EL ÍNDICE COMO STRING
        ).add_to(mapa)
    
    resultado_mapa = st_folium(mapa, width=700, key="mapa_ficha_datos")
    
    if excluidos > 0:
        st.warning(f"Se excluyeron {excluidos} registros sin coordenadas válidas.")
    
    # --- CAPTURA DEL CLICK (Corregidos los typos internos) ---
    ultimo_click = resultado_mapa.get("last_object_clicked_popup")

    if ultimo_click is not None:
        try:
            idx_click = int(ultimo_click)  # Ahora sí va a poder convertir el número
            registro = df_valido.loc[idx_click]

            st.subheader("Archivos Multimedia asociados")
            col_id_dataset = "id" if "id" in df_valido.columns else df_valido.columns[0]
            id_ocurrencia = str(registro[col_id_dataset])

            info_ds = DATASETS_INFO.get(clave_dataset)
            path_media = info_ds.get("PATH_MEDIA") if info_ds else None

            if path_media and path_media.exists():
                df_multimedia = pd.read_csv(path_media, sep=",", encoding="UTF-8")
                df_multimedia['CoreId'] = df_multimedia['CoreId'].astype(str)

                archivos_asociados = df_multimedia[df_multimedia['CoreId'] == id_ocurrencia]

                if not archivos_asociados.empty:
                    for _, archivo in archivos_asociados.iterrows():  
                        ruta = archivo.get("accessURI")
                        formato = str(archivo.get("format", "")).lower()  
                        titulo = archivo.get("title", "Elemento multimedia sin título") 

                        st.write(f"🎬 {titulo}")

                        if "image" in formato or ruta.endswith(('.jpg', '.jpeg', '.png', '.gif')):
                            st.image(ruta, caption=titulo, use_container_width=True)  
                        elif "audio" in formato or ruta.endswith(('.mp3', '.wav', '.ogg')):
                            st.audio(ruta)
                        else:
                            st.info(f"El formato del archivo ({formato}) no se puede previsualizar directamente.")
                else:
                    st.info("No hay multimedia para esta ocurrencia.")
            else:
                st.error("Archivo multimedia no encontrado.")
        except KeyError:
            st.error("Error. El punto marcado no coincide con el DataFrame filtrado")
        except Exception as e:
            st.error(f"Error inesperado: {e}")