import streamlit as st
import pandas as pd
import csv 
from constantes import DATASETS_INFO
from src.utilidades import obtener_fecha_y_hora_actual, configurar_sidebar, indicador_sidebar, busqueda_por_texto_libre, filtrar_dataframe, cargar_dataset

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Busqueda 

st.header("Búsqueda 🔍")

# Ejercicio 2.A (Búsqueda por texto libre)
st.subheader("Búsqueda por texto libre")

clave_dataset = st.session_state.get("dataset_elegido")

# Verifico que se haya seleccionado un dataset antes de mostrar las opciones de búsqueda
if clave_dataset:
    # Cargo el dataframe del dataset seleccionado
    df_result = cargar_dataset(clave_dataset)
    # Obtengo la lista de columnas del dataframe para mostrar en el selectbox
    columnas = df_result.columns.tolist()
    # Muestro el selectbox para elegir la columna y el input para ingresar el texto a buscar
    columna_elegida = st.selectbox("Selecciona la columna donde buscar:", columnas)
    texto_ingresado = st.text_input("Ingresa el valor a buscar: ")
    # Botón para ejecutar la búsqueda
    if st.button("Buscar coincidencias"):
        # Llamo a la función de búsqueda por texto libre y muestro los resultados
        if texto_ingresado:
            resultados = busqueda_por_texto_libre(df_result, columna_elegida, texto_ingresado) 
            # Muestro un mensaje con la cantidad de coincidencias encontradas y la tabla de resultados
            if not resultados.empty:
                st.success(f"Se encontraron {len(resultados)} coincidencias.")
                st.dataframe(resultados) # Muestra la tabla de resultados.
            else:
                # Si no se encontraron coincidencias, muestro un mensaje.
                st.info("No se encontraron registros que coincidan con tu búsqueda.")
        else:
            # Si el usuario no ingresó ningún texto, muestro un mensaje de error.
            st.error("Por favor, ingresa un texto antes de buscar.")
else:
    # Si no se ha seleccionado ningún dataset, muestro un mensaje de advertencia.
    st.warning(" Por favor, selecciona un dataset en el menú lateral.")



#Ejercicio 2C
#lista con los filtros seleccionados
filtros = {}

st.subheader("Búsqueda por filtros") #agrego titulo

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
usar_nombre = st.checkbox("Filtrar por nombre científico")
if usar_nombre:
    filtros["nombre"] = st.multiselect("Seleccione nombres cientificos",nombres_cientificos)

usar_observador = st.checkbox("Filtrar por observador")
if usar_observador:
     filtros["observador"] = st.text_input("Ingrese observador")

usar_pais = st.checkbox("Filtrar por país", disabled=(clave_dataset == 3))
if usar_pais:
   filtros["pais"] = st.multiselect("Seleccione países",paises)

usar_provincia = st.checkbox("Filtrar por provincia", disabled=(clave_dataset == 2 or clave_dataset == 1))
if usar_provincia:
    filtros["provincia"] = st.multiselect("Seleccione provincias",provincias)

usar_fecha = st.checkbox("Filtrar por fecha")
if usar_fecha:
    filtros["fecha_inicio"] = st.date_input("Fecha inicio")
    filtros["fecha_fin"] = st.date_input("Fecha fin")

#llamo a la funcion para filtrar el dataset
df_filtrado = filtrar_dataframe(df_result, filtros)

st.subheader("Resultados de la búsqueda") #agrego un subtitulo
st.write(f"Cantidad de registros encontrados: {len(df_filtrado)}") #muestro la cantidad de registros que contiene el dataset filtrado

#cargo en una lista, las columnas de interes, seleccionadas por nosotros, tambien con casos por cada dataset
if clave_dataset == 1:
    columnas_relevantes = ["scientificName", "country", "eventDate", "recordedBy"]
if clave_dataset == 2 :
    columnas_relevantes = ["scientificName", "publishingCountry", "eventDate", "recordedBy"] 
if clave_dataset == 3:
    columnas_relevantes = ["scientificName", "eventDate", "recordedBy"]

df_mostrar = df_filtrado[columnas_relevantes] #guardo en una variable los datos que contienen esas columnas dentro del dataset

st.dataframe(df_mostrar, use_container_width=True) #muestro el dataset con las columnas de interes en la pagina, de forma interactiva

# Acceso al detalle
registro_id = st.selectbox("Selecciona un índice", df_mostrar.index) #se le muestra al usuario los indices de los registros del dataset, y el usuario selecciona el que quiere visualizar.
if registro_id:
    st.write(df_mostrar.loc[registro_id]) #muestra en la pagina, el  registro seleccionado del dataset


#Ejercicio 2.D
dataset_seleccionado = DATASETS_INFO[clave_dataset]
dataset_final = df_filtrado.to_csv(index=False, sep=dataset_seleccionado["separador"], encoding=dataset_seleccionado["encoding"])
nombre_de_descarga = f"{dataset_seleccionado["nombre"]}_{obtener_fecha_y_hora_actual()}.csv"
st.download_button(
    label="Exportar resultado", 
    data= dataset_final, 
    file_name=nombre_de_descarga, 
    mime="text/csv",  
)

# Ejercicio 2.E
st.subheader("Resumen estadístico")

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