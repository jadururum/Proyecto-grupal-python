import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import folium

from constantes import DATASETS_INFO
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar, cargar_dataset, busqueda_por_texto_libre, filtrar_dataframe
from src.visualizacion import generar_mapa_colores
from streamlit_folium import st_folium
from src.validaciones_individuales import validad_latitud, validad_longitud

# Configuracion
mostrar_sidebar()
configurar_sidebar()
# Configuracion
clave=st.session_state.get("dataset_elegido")
df=cargar_dataset(clave)

indicador_sidebar(df)

# Sesión
clave_dataset = st.session_state.get("dataset_elegido")
filtros = st.session_state.get("filtros_busqueda")
texto = st.session_state.get("texto_busqueda")
columna = st.session_state.get("columna_busqueda")


# Pagina
st.header("Ficha de datos")

if st.button("Volver a Búsqueda"):
    st.switch_page("pages/03_Busqueda.py")


if texto and columna and clave_dataset:
    
    df = cargar_dataset(clave_dataset)
    resultados = busqueda_por_texto_libre(df, columna, texto) # importar
    df_filtrado = filtrar_dataframe(resultados, filtros) # importar
    
    info = DATASETS_INFO.get(clave_dataset)
    col_lat = info["col_lat"]
    col_lon = info["col_lon"]
    
    df_valido = df_filtrado.dropna(subset=[col_lat, col_lon])
    excluidos = len(df_filtrado) - len(df_valido)
    
    # Selector de criterio
    columnas_posibles = ["scientificName", "countryCode", "country", "stateProvince", "family"]
    opciones_color = [col for col in columnas_posibles if col in df_filtrado.columns] # importar funcion
    criterios = st.selectbox("Colorear puntos según:", opciones_color)
   
    mapa_colores = generar_mapa_colores(df_valido, criterios)
    
    # Construccion del mapa
    attr = (
    '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> '
    'contributors, &copy; <a href="https://cartodb.com/attributions">CartoDB</a>'
    )
    tiles = 'https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{-y}.png'
    mapa = folium.Map(location=[-34, -64], zoom_start=4, tiles=tiles, attr=attr)
    
    for idx, fila in df_filtrado.iterrows():  
        lat = str(fila.get(col_lat, ""))
        lon = str(fila.get(col_lon, ""))
        
        lat_valida, _ = validad_latitud(lat)
        lon_valida, _ = validad_longitud(lon)
            
        if lat_valida and lon_valida:
            
            valor = str(fila.get(criterios, ""))
            color_fila = mapa_colores.get(valor, "ff0000")
            folium.CircleMarker(
                location=[float(lat), float(lon)],
                radius=5,
                color=color_fila,
                fill_color=color_fila,
                fill_opacity=0.7,
                popup=str(idx)  # <-- EL POPUP DEBE SER EL ÍNDICE COMO STRING
            ).add_to(mapa)
        else:
            excluidos += 1
    
    resultado_mapa = st_folium(mapa, width=700)
    
    if excluidos > 0:
        st.warning(f"Se excluyeron {excluidos} registros sin coordenadas válidas.")
    
    # --- CAPTURA DEL CLICK (Corregidos los typos internos) ---
    ultimo_click = resultado_mapa.get("last_object_clicked_popup")

    if ultimo_click is not None:
        try:
            idx_click = int(ultimo_click)  # Ahora sí va a poder convertir el número
            registro = df_filtrado.loc[idx_click]

            st.subheader("Ficha del avistamiento")
            ficha = pd.DataFrame([{
            "Especie": registro.get("scientificName","Sin dato"),
            "Fecha": registro.get("eventDate","Sin dato"),
            "Familia":registro.get("family","Sin dato"),
            "País": registro.get("country","Sin dato"),
            "Latitud": registro[col_lat],
            "Longitud": registro[col_lon]
            }])

            st.dataframe(ficha,use_container_width=True)


            st.subheader("Archivos Multimedia asociados")
            col_id_dataset = "id" if "id" in df_filtrado.columns else df_valido.columns[0]
            id_ocurrencia = str(registro[col_id_dataset])

            info_ds = DATASETS_INFO.get(clave_dataset)
            nombre_ds = info_ds.get("nombre")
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

                        if nombre_ds == "xenocanto" and ("image" in formato or ruta.endswith(('.jpg', '.jpeg', '.png', '.gif'))):
                            continue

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
            
else:
    st.info("No hay resultados para mostrar.")
    st.stop()