import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from src.utilidades import porcentaje_columnas_df
def cantidad_de_localidades(df):
    """
    Genera un gráfico de barras en Streamlit con la cantidad de registros por ubicación.
    Prioriza columnas geográficas ('country', 'stateProvince', 'locality') 
    y permite al usuario elegir mediante un slider cuántas barras mostrar.
    """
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
    """
    Muestra un gráfico de barras del top 10 de registros por nivel taxonómico.
    Permite seleccionar entre clase, orden o familia mediante un menú lateral, 
    siempre que dichas columnas existan en el DataFrame.
    """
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
    """
    Genera un gráfico de líneas mostrando la evolución anual de los registros.
    Extrae el año de la columna 'eventDate' y notifica mediante texto en Streamlit 
    cuántos registros fueron excluidos por tener fechas inválidas o nulas.
    """
    #   convertir la columna a fecha
    df["eventDate"] = pd.to_datetime(df["eventDate"], errors="coerce", utc=True) #errors="coerce" convierte los valores inválidos a nulo
    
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
    

def datos_completitud(df):
    """
    Calcula el porcentaje de completitud(valores no nulos) por columna para un dataset.
    """
    dict_nulos = porcentaje_columnas_df(df)
    
    # Transformamos ya que queremos completitud
    datos_completitud = {col: (100.0 - val) for col, val in dict_nulos.items()}
    
    # Creamos el DataFrame
    df_completitud = pd.DataFrame(list(datos_completitud.items()), columns=['Columna', 'Completitud'])
    
    # Ordenamos de mayor a menor completitud
    df_completitud = df_completitud.sort_values(by='Completitud', ascending=True)
    
    df_filtrado = df_completitud[df_completitud['Completitud'] > 0]

    if df_filtrado.empty:
        df_filtrado = df_completitud

    fig, ax = plt.subplots(figsize=(10,12))

    st.subheader("Análisis de completitud de datos")
    # Gráfico de barras horizontales
    ax.barh(df_filtrado['Columna'], df_filtrado['Completitud'], color='green')
    
    ax.set_ylim(-0.5, len(df_filtrado) - 0.5)

    ax.set_title("Completitud de columnas (%)")
    ax.set_xlabel("Porcentaje de completitud")
    
    plt.tight_layout()
    
    st.pyplot(fig)
    with st.expander("Ver datos detallados"):
        st.dataframe(df_filtrado)
    plt.close(fig)
    
def generar_mapa_colores(df_valido, criterios):
    """
    Genera un diccionario que mapea valores únicos de una columna a colores hexadecimales.
    Utiliza la paleta 'tab20' de matplotlib para asignar un color distinto a cada 
    valor no nulo encontrado en la columna especificada.
    """
    valores_unicos = df_valido[criterios].dropna().unique()
    colores_mapa = plt.cm.get_cmap("tab20", len(valores_unicos))
    mapa_colores = {}
    for i, valor in enumerate(valores_unicos):
        color_hex = mcolors.to_hex(colores_mapa(i))
        mapa_colores[valor] = color_hex
    return mapa_colores