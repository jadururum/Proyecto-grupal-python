import streamlit as st
from pathlib import Path
from src.utilidades import configurar_sidebar, indicador_sidebar,cargar_dataset, generar_grafico_completitud, preparar_datos_completitud, obtener_datasets, leer_dataset, calcular_metricas, crear_grafico
import matplotlib.pyplot as plt
from constantes import DATASETS_INFO
import pandas as pd
configurar_sidebar()

indicador_sidebar()

st.header("Visualización")

def cantidad_de_localidades(df):
    st.subheader("Visuliación de registros por localidad")
    n = st.slider("Cantidad de ubicaciones a mostrar", min_value=2, max_value=10, value=5)

    if "country" in df.columns and df["country"].nunique() > 1:
        contador = df["country"].value_counts().head(n).reset_index()
        columna = "country"
    elif "stateProvince" in df.columns:
        contador = df["stateProvince"].value_counts().head(n).reset_index()
        columna = "stateProvince"
    elif "locality" in df.columns:
        contador = df["locality"].value_counts().head(n).reset_index()
        columna = "locality"

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.bar(contador[columna], contador["count"])

    ax.set_title("Registros por localidad")
    ax.set_xlabel("Localidad")
    ax.set_ylabel("Cantidad de registros")
    plt.xticks(rotation=60, ha="right")

    st.pyplot(fig)


def nivel_taxonomico(df):
    st.subheader("Visualización de registros por nivel taxonómico")

    #el usuario selecciona el nivel 
    posibles = ["class", "order", "family"]
    opciones = [col for col in posibles if col in df.columns]

    #si alguna de las opciones esta dentro del df
    if opciones : 
        nivel = st.sidebar.selectbox("Seleccionar nivel taxonómico", opciones)

        #cuenta los valores que aparecen en el nivel seleccionado
        conteo = df[nivel].value_counts().sort_values(ascending=False).nlargest(10)

        #ajusto lo que se mostrara con matplotlib
        #creo la figura como grafico de barras utilizando el conteo obtenido con value_counts
        fig, ax = plt.subplots(figsize=(12, 6))
        conteo.plot(kind="bar", ax=ax,color="skyblue")

        ax.set_title(f"Top 10 {nivel.capitalize()} más frecuentes") #pongo solo el  top 10 con mas apariciones pq sino queda todo ilegible
        ax.set_xlabel(nivel.capitalize()) 
        ax.set_ylabel("Cantidad de registros") 
        plt.xticks(rotation=60)

        st.pyplot(fig)
    else :
        st.error("Este dataset no contiene columnas taxonómicas disponibles.")
        
        
def grafico_registros_anual(df):
    #   convertir la columna a fecha
    df["eventDate"] = pd.to_datetime(df["eventDate"], errors="coerce") #errors="coerce" convierte los valores inválidos a nulo
    
    #   extraigo el año
    df["year"] = df["eventDate"].dt.year
    
    registros_por_anio = df["year"].value_counts().sort_index() # ordena de menor a mayor
    #   creo el grafico 
    fig, ax = plt.subplots()
    ax.plot(
    registros_por_anio.index,   # años
    registros_por_anio.values,  # cantidad
    )

    st.subheader("Visuliación de registros por año")
    ax.set_title("Registros por año")
    ax.set_xlabel("Año")
    ax.set_ylabel("Cantidad de registros")
    excluidos = df["eventDate"].isna().sum()

    # Mostrarlo en Streamlit
    st.pyplot(fig)
    st.write(f"Registros excluidos por fecha inválida o nula: {excluidos}")
    plt.close(fig)
    

# obtengo el dataset elegido en el sidebar y llamo a las funcion creadas 
clave_dataset = st.session_state.get("dataset_elegido")
if clave_dataset:
    df = cargar_dataset(clave_dataset)
    
    # Ejercicio 3A
    cantidad_de_localidades(df)

    # Ejercicio 3B
    grafico_registros_anual(df)
    
    # Ejercicio 3C
    nivel_taxonomico(df)


    # Ejercicio 3.D (Parte 2)
    st.subheader("Análisis de completitud de datos 📊")

    config_dataset = DATASETS_INFO[clave_dataset]
        # Obtenemos los datos procesados
    df_completitud = preparar_datos_completitud(config_dataset) 
        # Generamos el gráfico
    fig = generar_grafico_completitud(df_completitud, clave_dataset)   
        # Lo mostramos
    st.pyplot(fig) 
    # Mostrar la tabla (Para ver con detalle los datos)
    with st.expander("Ver datos detallados"):
        st.dataframe(df_completitud)
    
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral.")


#Ejercicio 3.E Parte 2

resultados = []

#calculo las metricas de cada dataset encontrado
for dataset_id, info in DATASETS_INFO.items():
    ruta = info["PATH_SALIDA"]

    #verifico si existe el dataset procesado
    if not ruta.exists():
        st.warning(f"No se encontró {info['nombre']}")
        continue
    try:
        #guardo el dataset, calculo sus metricas y lo guardo en la lista de resultados
        df = leer_dataset(info)
        metricas = calcular_metricas(df, info)
        resultados.append({"dataset":info["nombre"],**metricas})

    except Exception as e:

        st.error(f"Error en {info['nombre']}")
        st.exception(e)

st.title("Comparativa de datasets 📊")
st.write("Datasets encontrados:")

for r in resultados:
    st.write("-", r["dataset"])

#si encontre mas de un dataset
if len(resultados) > 1:
    #genero el dataframe para mostrar
    df_mostrar = pd.DataFrame(resultados)

    fig = crear_grafico(df_mostrar)
    st.pyplot(fig)
    st.dataframe(df_mostrar)

#sino, muestro que paso
elif len(resultados) == 1:
    st.info("Solo hay un dataset procesado.")
else:
    st.warning("No hay datasets procesados.")