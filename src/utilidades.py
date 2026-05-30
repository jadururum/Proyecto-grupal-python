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
def preparar_registro(estructura_A, nombre_dataset, ultimo_id):
    """
    Esta función prepara un nuevo registro para ser agregado a un dataset, tomando la información de la estructura A y asignándole un nuevo ID.
    Recibe la estructura A, el nombre del dataset al que se va a agregar el registro
    y el último ID utilizado en ese dataset. Retorna una lista con los datos del nuevo registro listos para ser escritos en el archivo CSV.
    """
    # Acceder al subdiccionario del dataset elegido
    registro_dict = estructura_A[nombre_dataset]

    nuevo_id = ultimo_id + 1

    # Copiar y agregar ID
    registro_completo = registro_dict.copy()
    registro_completo["ID"] = nuevo_id

    # obtengo las columnas de los datos de la estructura A, y las cargo junto a sus datos en una lista para agregar al csv
    fila_csv = [] #lista donde cargare los datos a agregar en el dataset
    columnas = list(registro_completo.keys())
    for col in columnas:
        fila_csv.append(registro_completo[col])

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
    #   Inicializo el session_state si no existe
    if "dataset_elegido" not in st.session_state:
        st.session_state["dataset_elegido"] = list(DATASETS_INFO.keys())[0]
    
    #selector en el side bar
    dataset_elegido = st.sidebar.selectbox(
        "Elegí un dataset",
        options = list(DATASETS_INFO.keys()),
        index=list(DATASETS_INFO.keys()).index(st.session_state["dataset_elegido"])
    )

    #   Cargar y guardar en session_state
    if dataset_elegido not in st.session_state or st.session_state["dataset_elegido"] != dataset_elegido:
        st.session_state["df"] = cargar_dataset(dataset_elegido)
        st.session_state["dataset_elegido"] = dataset_elegido
        st.session_state["fecha_hora_seleccion"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Agregado para el ejercicio 1.C
    elif "df" not in st.session_state:
        st.session_state["df"] = cargar_dataset(dataset_elegido)

# Parte 2- Ejercicio 1.C
def indicador_sidebar():
    """
    Agrega en el sidebar un indicador con la info del dataset seleccionado.
    """
    st.sidebar.markdown("---") 
    st.sidebar.markdown("### Información del Dataset")
    
    if "dataset_elegido" in st.session_state and "df" in st.session_state:
        clave = st.session_state["dataset_elegido"]
        nombre = DATASETS_INFO[clave]["nombre"]
        cantidad_registros = len(st.session_state["df"]) 
        fecha_hora = st.session_state.get("fecha_hora_seleccion", "Fecha no disponible")
        
        st.sidebar.write(f"**Nombre del dataset:** {nombre}")
        st.sidebar.write(f"**Cantidad de registros:** {cantidad_registros}")
        st.sidebar.write(f"**Fecha y hora de selección:** {fecha_hora}")

# Parte 2- Ejercicio 2.A
def busqueda_por_texto_libre(dataset, columna, texto):
    """
    Busca coincidencias de un texto dentro de una columna específica del dataset.
    Returna una lista con los registros que coincidan.
    """
    resultados = [] # Declaro una lista vacía.

    busqueda_lower = texto.lower().strip() # Transformamos todo a minúscula para que cumpla con ser case-insensitive.

    with open(dataset["PATH"], "r", encoding=dataset["encoding"]) as dataset:
        lector = csv.DictReader(dataset)

        for fila in lector:
            valor_columna = str(fila.get(columna,"")).lower()

            if busqueda_lower in valor_columna:
                resultados.append(fila)
 
    return resultados

# Funcion usada para el ejercicio 2B de la segunda parte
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

def obtener_datasets(carpeta_principal):
    datasets = []
    carpeta_principal = Path(carpeta_principal)

    # Recorrer carpetas
    for carpeta in carpeta_principal.iterdir():

        if carpeta.is_dir():

            archivos = list(carpeta.glob("*.csv"))
            archivos += list(carpeta.glob("*.txt"))

            if archivos:

                datasets.append({
                    "nombre": carpeta.name,
                    "archivo": archivos[0]
                })

    return datasets


def leer_dataset(ruta_archivo):

    # CSV
    if ruta_archivo.suffix == ".csv":

        df = pd.read_csv(ruta_archivo)

    # TXT
    elif ruta_archivo.suffix == ".txt":

        df = pd.read_csv(
            ruta_archivo,
            sep=","
        )

    else:
        raise ValueError(
            "Formato no soportado"
        )

    # Normalizar columnas
    df.columns = df.columns.str.upper()

    return df


def calcular_metricas(df):
    total_registros = len(df)
    # Coordenadas válidas
    coord_validas = (
        df["LATITUD"].notna() &
        df["LONGITUD"].notna()
    ).mean() * 100

    # Fechas válidas
    fechas_validas = pd.to_datetime(
        df["FECHA"],
        errors="coerce"
    ).notna().mean() * 100

    # Campos completos
    campos_completos = (
        df.notna().mean().mean()
    ) * 100

    return {

        "Registros":
            total_registros,

        "Coord válidas":
            round(coord_validas, 2),

        "Fecha válida":
            round(fechas_validas, 2),

        "Campos completos":
            round(campos_completos, 2)
    }


def crear_grafico(df_resumen):

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    x = range(len(df_resumen))

    ax.bar(
        x,
        df_resumen["Coord válidas"],
        width=0.25,
        label="Coord válidas"
    )

    ax.bar(
        [i + 0.25 for i in x],
        df_resumen["Fecha válida"],
        width=0.25,
        label="Fecha válida"
    )

    ax.bar(
        [i + 0.50 for i in x],
        df_resumen["Campos completos"],
        width=0.25,
        label="Campos completos"
    )

    ax.set_xticks(
        [i + 0.25 for i in x]
    )

    ax.set_xticklabels(
        df_resumen["Dataset"]
    )

    ax.set_ylabel("Porcentaje")

    ax.set_title(
        "Comparación de datasets"
    )

    ax.legend()

    ax.grid(axis="y")

    plt.tight_layout()

    return fig