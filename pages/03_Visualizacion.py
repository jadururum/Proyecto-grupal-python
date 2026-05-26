import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar,cargar_dataset
import matplotlib.pyplot as plt

configurar_sidebar()

indicador_sidebar()


# Ejercicio 3C
def nivel_taxonomico(df):
    st.header("Visualización de registros por nivel taxonómico")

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

# obtengo el dataset elegido en el sidebar y llamo a la funcion creada 
clave_dataset = st.session_state.get("dataset_elegido")
if clave_dataset:
    df = cargar_dataset(clave_dataset)
    nivel_taxonomico(df)
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral.")