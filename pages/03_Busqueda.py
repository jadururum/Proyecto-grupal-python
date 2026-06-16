import streamlit as st
import pandas as pd
import csv 
import math
from constantes import DATASETS_INFO
from src.utilidades import obtener_fecha_y_hora_actual, configurar_sidebar, indicador_sidebar, busqueda_por_texto_libre, filtrar_dataframe, cargar_dataset, mostrar_sidebar

mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

#Esta es la pagina de Busqueda 

st.header("Búsqueda 🔍")

clave_dataset = st.session_state.get("dataset_elegido")
dataset_seleccionado = DATASETS_INFO[clave_dataset]

# Ejercicio 2.A (Búsqueda por texto libre)
st.subheader("Búsqueda por texto libre")
# Verifico que se haya seleccionado un dataset antes de mostrar las opciones de búsqueda
if clave_dataset:
    # Cargo el dataframe del dataset seleccionado
    df_result = cargar_dataset(clave_dataset)
    # Obtengo la lista de columnas del dataframe para mostrar en el selectbox
    columnas = df_result.columns.tolist()
    # Muestro el selectbox para elegir la columna y el input para ingresar el texto a buscar
    columna_elegida = st.selectbox("Selecciona la columna donde buscar:", columnas)
    texto_ingresado = st.text_input("Ingresa el valor a buscar: ")

    if texto_ingresado:
        resultados = busqueda_por_texto_libre(df_result, columna_elegida, texto_ingresado)
    else:
        resultados = pd.DataFrame() # Si no se ha ingresado ningún texto, mantenemos el dataframe de resultados vacío para evitar errores en los siguientes bloques de código.
    
    
    if st.button("Buscar coincidencias"):
        if not texto_ingresado:
            st.warning("Por favor, ingresa un valor para buscar.")
        elif resultados.empty:
            st.info("No se encontraron registros que coincidan con tu búsqueda.")
        else:
            st.success(f"Se encontraron {len(resultados)} coincidencias.")   
else:
    # Si no se ha seleccionado ningún dataset, muestro un mensaje de advertencia.
    st.warning(" Por favor, selecciona un dataset el menú lateral.")
    
#Ejercicio 2C
#lista con los filtros seleccionados
filtros = {}

# agrego un subtitulo para la sección de filtros
st.subheader("Filtros para la búsqueda")

# desactivo los filtros si no hay texto ingresado o si no se encontraron resultados
desactivar = not texto_ingresado or resultados.empty

# guardo los datos de las columnas por las que se puede filtrar
nombres_cientificos = sorted(df_result["scientificName"].dropna().unique())
# uso un caso especial para cada dataset, ya que tienen distintos nombres en sus campos
if clave_dataset == 2 :
    paises = sorted(df_result["publishingCountry"].dropna().unique())
else:
    if clave_dataset == 3:
        provincias = sorted(df_result["stateProvince"].dropna().unique())
        paises = []
    if clave_dataset == 1:
        paises = sorted(df_result["country"].dropna().unique())

#checkbox para cada filtro
usar_nombre = st.checkbox("Filtrar por nombre científico", disabled=desactivar)
if usar_nombre:
    filtros["nombre"] = st.multiselect("Seleccione nombres cientificos",nombres_cientificos)

usar_observador = st.checkbox("Filtrar por observador", disabled=desactivar)
if usar_observador:
     filtros["observador"] = st.text_input("Ingrese observador")

usar_pais = st.checkbox("Filtrar por país", disabled=(clave_dataset == 3) or desactivar)
if usar_pais:
   filtros["pais"] = st.multiselect("Seleccione países",paises)

usar_provincia = st.checkbox("Filtrar por provincia", disabled=(clave_dataset == 2 or clave_dataset == 1) or desactivar)
if usar_provincia:
    filtros["provincia"] = st.multiselect("Seleccione provincias",provincias)

usar_fecha = st.checkbox("Filtrar por fecha", disabled=desactivar)
if usar_fecha:
    filtros["fecha_inicio"] = st.date_input("Fecha inicio")
    filtros["fecha_fin"] = st.date_input("Fecha fin")

#llamo a la funcion para filtrar el dataset
if not desactivar:
    df_filtrado = filtrar_dataframe(resultados, filtros)
else:
    st.info("💡 Realice una búsqueda por texto para aplicar los filtros.")
    df_filtrado = pd.DataFrame() #creo un dataframe vacio para evitar errores en el siguiente bloque de código
st.subheader("Resultados de la búsqueda") #agrego un subtitulo

#cargo en una lista, las columnas de interes, seleccionadas por nosotros, tambien con casos por cada dataset
if clave_dataset == 1:
    columnas_relevantes = ["scientificName", "country", "eventDate", "recordedBy", "latitudeDecimal", "longitudeDecimal"]
elif clave_dataset == 2:
    columnas_relevantes = ["scientificName", "publishingCountry", "eventDate", "recordedBy", "decimalLatitude", "decimalLongitude"]
elif clave_dataset == 3:
    columnas_relevantes = ["scientificName", "eventDate", "recordedBy", "decimalLatitude", "decimalLongitude"]
else:
    columnas_relevantes = []  # caso clave_dataset invalida

if not desactivar:
    st.write(f"Cantidad de registros encontrados: {len(df_filtrado)}") #muestro la cantidad de registros que contiene el dataset filtrado
    df_mostrar = df_filtrado[columnas_relevantes] #guardo en una variable los datos que contienen esas columnas dentro del dataset

# Cantidad de registros por página
registros_por_pagina = 5
total_registros = len(df_mostrar)
total_paginas = math.ceil(total_registros / registros_por_pagina)

# Selector de página
pagina = st.number_input("Página:", min_value=1, max_value=total_paginas, value=1)

# Calcular inicio y fin
inicio = (pagina - 1) * registros_por_pagina
fin = inicio + registros_por_pagina

# Muestro solo los registros de esa página
st.dataframe(df_mostrar.iloc[inicio:fin], use_container_width=True)

st.write(f"Mostrando página {pagina} de {total_paginas}") 
# Acceso al detalle
registro_id = st.selectbox("Selecciona un índice", df_mostrar.index) #se le muestra al usuario los indices de los registros del dataset, y el usuario selecciona el que quiere visualizar.
detalle_registro= df_mostrar.loc[registro_id]
st.write(detalle_registro) #muestra en la pagina, el  registro seleccionado del dataset


#Ejercicio 2.D
st.subheader("Exportar resultados de la búsqueda") #agrego un subtitulo
dataset_final = df_filtrado.to_csv(index=False, sep=dataset_seleccionado["separador"], encoding=dataset_seleccionado["encoding"])
nombre_de_descarga = f"{dataset_seleccionado["nombre"]}_{obtener_fecha_y_hora_actual()}.csv"
st.download_button(
    label="Exportar resultado", 
    data= dataset_final, 
    file_name=nombre_de_descarga, 
    mime="text/csv", disabled=desactivar 
    )

# Ejercicio 2.E
st.subheader("Resumen estadístico")

if not desactivar:
    especies_unicas = df_filtrado["scientificName"].nunique()
    if clave_dataset == 2:
        paises_representados = df_filtrado["publishingCountry"].nunique()
    elif clave_dataset == 3:
        paises_representados = "No disponible para este dataset"
    else:
        paises_representados = df_filtrado["country"].nunique()

    if clave_dataset == 2 or clave_dataset == 1:
        provincias_representadas = "No disponible para este dataset"
    else:
        provincias_representadas = df_filtrado["stateProvince"].nunique()

    observadores = df_filtrado["recordedBy"].nunique()

    st.write(f"Cantidad de especies únicas: {especies_unicas}")
    st.write(f"Países representados: {paises_representados}")
    st.write(f"Provincias representadas: {provincias_representadas}")
    st.write(f"Cantidad de observadores que aportaron sus hallazgos: {observadores}")
else:
    st.info("Ingrese criterios de búsqueda para generar un resumen estadístico.")

if st.button("Ver Ficha", disabled= desactivar):
    st.session_state["filtros_busqueda"] = filtros
    st.session_state["texto_busqueda"] = texto_ingresado
    st.session_state["columna_busqueda"] = columna_elegida
    st.switch_page("pages/07_Ficha_de_datos.py")

