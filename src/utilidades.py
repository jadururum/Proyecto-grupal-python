import csv
from datetime import datetime
from pathlib import Path
from constantes import DATASETS_INFO
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Ejercicio 2. B
def getColumnas(dataset_actual):
    """
    Funcion getColumnas recibe la informacion de un dataset y retorna una lista con todas las columnas del dataset, los encabezados
    """
    #Abro el dataset con los datos que me paso el programa principal
    try:
     with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        reader = csv.reader(dataset, delimiter = dataset_actual["separador"]) 
    
        header = next(reader)
    #devuelvo las columnas
     return header
    except FileNotFoundError:
        print(f"Error: Archivo {dataset_actual["PATH"]} no encontrado")
    except Exception as e:
        print(f"Error: {e}")

# Ejercicio 2.C
def return_index_position(header: list):
    """
    Recibe la lista del header(encabezado) que retorna la función
    "getColumnas" y devuelve un diccionario con el índice de
    las columnas.
    """
    indices = {} # Diccionario para guardar los resultados.
    for indice, columna in enumerate(header):
        indices[columna] = indice

    return indices

# Ejercicio 2.D
def return_total_records(dataset_actual):
    """
    Recibe el dataset seleccionado y devuelve
    la cantidad de registros que hay en el
    dataset.
    """
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        next(csv_reader) # Me salto el encabezado
        
        return sum(1 for fila in csv_reader)

# Ejercicio 7.A
def obtener_fecha_y_hora_actual():
    """
    Función que obtiene la fecha y hora actual en el formato "YYYY-MM-DD HH:MM:SS".
    Retorna una cadena con la fecha y hora formateada.
    """
    # Obtener la fecha y hora actual
    fecha_hora_actual = datetime.now()
    # Formatear la fecha y hora en el formato deseado
    fecha_hora_formateada = fecha_hora_actual.strftime("%Y-%m-%d %H:%M:%S")
    return fecha_hora_formateada

# Ejercicio 5.A
def existen_las_columnas(columnas, header):
    """
    Retorna un diccionario con las columnas encontradas y un lista con las que no encontro
    """
    #Pone en minuscula a los nombres de los registros del dataset y elimina espacios
    mapa_header = {col.lower().strip(): col for col in header}                                      

    traductor = {}
    columnas_invalidas = []

    for col in columnas:
        col_limpia = col.lower().strip()
        #Si el nombre del registro ingresado esta en el dataset se agrega al traductor
        if col_limpia in mapa_header:                                                               
            traductor[col] = mapa_header[col_limpia]  #Clave = nombre del registro ingresado, Valor = nombre normalizado
        #Sino se agrega a una lista con los nombre de registros no encontrados
        else:
            columnas_invalidas.append(col)  

    return traductor, columnas_invalidas



# Ejercicio 4.B

def generar_registro_vacio(columnas):
    """
    Recibe la lista de columnas del dataset y
    genera un registro vacío con valores
    inicializados. 
    """
    registro = {c: "" for c in columnas if c.lower() not in ('id', 'occurrenceid')}
    
    return registro



# Ejercicio 4.D

def preparar_registro(estructura_A, nombre_dataset, archivo_csv):
    """
    Prepara un nuevo registro para ser agregado a un dataset.
    Lee el archivo CSV para encontrar el último numero de  ID y genera el nuevo.
    Retorna una lista con los datos listos para escribir en el CSV.
    """

    # Leo el archivo y consigo  el último ID del dataset correspondiente
    with open(archivo_csv, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        ids = [] #almaceno los ids del dataset
        for fila in reader:
            if nombre_dataset == "xenocanto":
                # IDs tipo "XC999540" porque asi es el formato en xenocanto
                if fila.get("catalogNumber"):
                    num = int(fila["catalogNumber"].replace("XC", "")) #con el replace quito posibles prefijos que molesten
                    ids.append(num)
            elif nombre_dataset == "inaturalist":
                if fila.get("id"):   #verifico si tiene columna id
                    ids.append(int(fila["id"]))
            elif nombre_dataset == "iadiza":
                if fila.get("gbifID"):
                    ids.append(int(fila["gbifID"]))

        ultimo_id = max(ids) if ids else 0 #de esos ids, tomo el valor maximo para asi saber el ultimo, pq pueden estar desordenados

    # Genero nuevo ID según dataset
    if nombre_dataset == "xenocanto":
        nuevo_id = f"XC{ultimo_id + 1}"
    elif nombre_dataset == "inaturalist":
        nuevo_id = ultimo_id + 1
    elif nombre_dataset == "iadiza":
        nuevo_id = ultimo_id + 1
    else:
        nuevo_id = ultimo_id + 1  # fallback genérico

    # Copio estructura y agrego ID
    registro_completo = estructura_A[nombre_dataset].copy()
    if nombre_dataset == "xenocanto":
        registro_completo["catalogNumber"] = nuevo_id
    elif nombre_dataset == "inaturalist":
        registro_completo["id"] = nuevo_id
    elif nombre_dataset == "iadiza":
        registro_completo["gbifID"] = nuevo_id
    else:
        registro_completo["ID"] = nuevo_id

    # Convertir a lista para CSV
    fila_csv = [registro_completo[col] for col in registro_completo.keys()]

    return fila_csv


# Ejercicio 7.B
def registrar_en_log(dataset_actual, operacion, cantidad, error = 0):
    """
    Función que registra en un archivo de log las operaciones realizadas sobre los datasets.
    Recibe el dataset actual, la operación realizada, la cantidad de registros afectados y un indicador
    """
    # Defino el formato
    fecha = obtener_fecha_y_hora_actual()
    if error == 0:
     linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | {cantidad} registros\n"
    else:
       linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | 0 registros | ERROR \n"
    try:
        with open(Path('..')/"logs"/"operations.log", "a", encoding=dataset_actual["encoding"]) as f:
            f.write(linea)
    except FileNotFoundError:
        print("No se encontró la carpeta 'logs'.")
        
def cargar_dataset(dataset_actual):
    """
    Recibe el nombre del dataset y lo carga como DataFrame de pandas
    """
    
    info = DATASETS_INFO[dataset_actual]
    df = pd.read_csv(
        info["PATH"],
        sep = info["separador"],
        encoding = info["encoding"]
    )
    return df

# Parte 2- Ejercicio 1.B
def configurar_sidebar():
    """
    Muestra el selector de dataset en el sidebar
    y lo guarda en session_state.
    """
    # Inicializo el session_state si no existe, ya que al abrir la página siempre está seleccionado por defecto el primer dataset.
    if "dataset_elegido" not in st.session_state:
        primer_dataset = list(DATASETS_INFO.keys())[0]
        st.session_state["dataset_elegido"] = primer_dataset
        st.session_state["fecha_hora_seleccion"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    #selector en el side bar
    dataset_elegido = st.sidebar.selectbox(
        "Elegí un dataset",
        options = list(DATASETS_INFO.keys()),
        index=list(DATASETS_INFO.keys()).index(st.session_state["dataset_elegido"])
    )

    #   Cargar y guardar en session_state
    if dataset_elegido !=st.session_state.get("dataset_elegido"):
        st.session_state["dataset_elegido"] = dataset_elegido
        st.session_state["fecha_hora_seleccion"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Agregado para el ejercicio 1.C

# Parte 2- Ejercicio 1.C
def indicador_sidebar():
    """
    Agrega en el sidebar un indicador con la info del dataset seleccionado.
    """
    st.sidebar.markdown("---") 
    st.sidebar.markdown("### Información del Dataset")
    
    if "dataset_elegido" in st.session_state:
        clave = st.session_state["dataset_elegido"]
        nombre = DATASETS_INFO[clave]["nombre"]
        cantidad_registros = DATASETS_INFO[clave]["cant"]
        fecha_hora = st.session_state.get("fecha_hora_seleccion", "Fecha no disponible")
        
        st.sidebar.write(f"**Nombre del dataset:** {nombre}")
        st.sidebar.write(f"**Cantidad de registros:** {cantidad_registros}")
        st.sidebar.write(f"**Fecha y hora de selección:** {fecha_hora}")

# Parte 2- Ejercicio 2.A
def busqueda_por_texto_libre(dataset, columna, texto):
    """
    Busca coincidencias de un texto dentro de una columna específica de un DataFrame de Pandas.
    Retorna un DataFrame filtrado con los resultados.
    """
    busqueda_lower = texto.lower().strip() # Transformamos todo a minúscula para que cumpla con ser case-insensitive.

    resultados = dataset[dataset[columna].astype(str).str.contains(busqueda_lower, case=False, na=False)]
 
    return resultados


def filtrar_dataframe(df, filtros):
    """Esta funcion recibe un dataframe y un diccionario con los filtros a usar para dicho dataframe, y retorna uno nuevo con solo los registros que cumplan con dichos filtros"""
    
    clave_dataset = st.session_state.get("dataset_elegido")
    df_filtrado = df.copy()
    # eliminar filas vacias, solo teniendo en cuenta los filtros
    df_filtrado = df_filtrado.dropna(
        subset=[
        "scientificName",
        "recordedBy",
        "eventDate"
    ])
    # filtrado de nombre cientifico
    if "nombre" in filtros:
        if filtros["nombre"]:
            df_filtrado = df_filtrado[df_filtrado["scientificName"].isin(filtros["nombre"])]
    # filtrado de observador
    if "observador" in filtros:
        texto = filtros["observador"]
        if texto:
            df_filtrado = df_filtrado[df_filtrado["recordedBy"].str.contains(texto,case=False,na=False)]

    # filtrado de paises
    if "pais" in filtros:
        if filtros["pais"]:
            #aca uso un caso especial ya que el dataset de inaturalist usa otro nombre para el campo
            if clave_dataset == 2:
                df_filtrado = df_filtrado[df_filtrado["publishingCountry"].isin(filtros["pais"])]
                df_filtrado = df_filtrado.dropna(subset=["publishingCountry"])
            else:
                df_filtrado = df_filtrado[df_filtrado["country"].isin(filtros["pais"])]
                df_filtrado = df_filtrado.dropna(subset=["country"])

    # filtrado de provincias
    if "provincia" in filtros:
        if filtros["provincia"]:
            df_filtrado = df_filtrado[df_filtrado["stateProvince"].isin(filtros["provincia"])]

    # convertir columna a fecha
    df_filtrado["eventDate"] = pd.to_datetime(df_filtrado["eventDate"],errors="coerce", utc="True")

    # eliminar fechas invalidas
    df_filtrado = df_filtrado.dropna(subset=["eventDate"])
    # filtrado de fechas
    if "fecha_inicio" in filtros and "fecha_fin" in filtros:
        # primero convierto las fechas de inicio y fin a mismo formato
        inicio = pd.to_datetime(filtros["fecha_inicio"], utc="True")
        fin = pd.to_datetime(filtros["fecha_fin"], utc="True")
        # y hago el filtrado
        df_filtrado = df_filtrado[(df_filtrado["eventDate"] >= inicio) & (df_filtrado["eventDate"] <= fin)]

    return df_filtrado

def preparar_datos_completitud(dataset_actual):
    """
    Calcula el porcentaje de completitud(valores no nulos) por columna para un dataset.
    """
    # Llamamos a la función 2F
    from src.exploracion_de_datos import procentaje_columnas
    dict_nulos = procentaje_columnas(dataset_actual)
    
    # Transformamos ya que queremos completitud
    datos_completitud = {col: (100.0 - val) for col, val in dict_nulos.items()}
    
    # Creamos el DataFrame
    df = pd.DataFrame(list(datos_completitud.items()), columns=['Columna', 'Completitud'])
    
    # Ordenamos de mayor a menor completitud
    df = df.sort_values(by='Completitud', ascending=True)
    
    return df

def generar_grafico_completitud(df, clave):
    """
    Genera el gráfico de completitud.
    """
    # Si el dataset es el de xenocanto, hago el gráfico más grande porque tiene muchas columnas.
    if clave == 3:
        fig, ax = plt.subplots(figsize=(10, 30))
    else:
        fig, ax = plt.subplots(figsize=(10,12))
    # Gráfico de barras horizontales
    ax.barh(df['Columna'], df['Completitud'], color='green')
    
    ax.set_title("Completitud de columnas (%)")
    ax.set_xlabel("Porcentaje de completitud")
    
    plt.tight_layout()
    
    return fig # Devolvemos la figura lista