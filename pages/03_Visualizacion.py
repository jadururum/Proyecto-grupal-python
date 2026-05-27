import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar,cargar_dataset, generar_grafico_completitud, preparar_datos_completitud
import matplotlib.pyplot as plt
from constantes import DATASETS_INFO
configurar_sidebar()

indicador_sidebar()

st.header("Visualización")
# Ejercicio 3C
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

# obtengo el dataset elegido en el sidebar y llamo a la funcion creada 
clave_dataset = st.session_state.get("dataset_elegido")
if clave_dataset:
    df = cargar_dataset(clave_dataset)
    nivel_taxonomico(df)
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral.")

# Ejercicio 3.D (Parte 2)

st.subheader("Análisis de completitud de datos 📊")

if clave_dataset:
    config_dataset = DATASETS_INFO[clave_dataset]
    # Creamos un botón para mostrar el gráfico
    if st.button("Analizar completitud"):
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
    st.warning ("Por favor, selecciona un dataset en el menú lateral.")