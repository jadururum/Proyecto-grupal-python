import csv
from datetime import datetime
from pathlib import Path
from constantes import DATASETS_INFO
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import os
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

def generar_grafico_completitud(df):
    """
    Genera el gráfico de completitud.
    """
    df_filtrado = df[df['Completitud'] > 0]

    if df_filtrado.empty:
        df_filtrado = df

    fig, ax = plt.subplots(figsize=(10,12))
    # Gráfico de barras horizontales
    ax.barh(df_filtrado['Columna'], df_filtrado['Completitud'], color='green')
    
    ax.set_ylim(-0.5, len(df_filtrado) - 0.5)

    ax.set_title("Completitud de columnas (%)")
    ax.set_xlabel("Porcentaje de completitud")
    
    plt.tight_layout()
    
    return fig # Devolvemos la figura lista

#Las funciones siguientes se usan para el ej 3.E de la parte 2

def obtener_datasets(carpeta_principal):
    """Esta funcion recibe la informacion de donde buscar datasets y retorna un diccionario 
    con informacion de todos los dataset que encontro dentro de esa carpeta y sus subcarpetas
    """
    datasets = []
    carpeta_principal = Path(carpeta_principal)

    #recorro las carpetas
    for carpeta in carpeta_principal.iterdir():
        #si tengo un dataset adentro lo agrego a la lista
        if carpeta.is_dir():

            archivos = list(carpeta.rglob("*.csv"))
            archivos += list(carpeta.rglob("*.txt"))

            #si mi lista no esta vacia, agrego la info de los dataset a un diccionario
            if archivos:
                datasets.append({"nombre": carpeta.name,"archivo": archivos[0]})
    #retorno el diccionario con info de los dataset que encontre
    return datasets


def leer_dataset(info_dataset):
    """Esta funcion recibe la informacion sobre un dataset encontrado, lo lee y normaliza sus columnas
    retorna un dataframe en base a dicho dataset, con sus columnas normalizadas
    """
    ruta = info_dataset["PATH_SALIDA"]
    separador = info_dataset["separador"]
    encoding = info_dataset["encoding"]

    df = pd.read_csv(ruta,sep=separador,encoding=encoding)

    # Normalizar columnas
    df.columns = (df.columns.str.strip().str.upper())

    return df

def calcular_metricas(df, info_dataset):
    """Esta funcion calcula las metricas (porcentajes) de cada dataset y retorna un diccionario con esas metricas
    Recibe un dataframe normalizado, y la informacion de dicho dataset para poder procesarlo"""
    total_registros = len(df)

    #normalizo la informacion
    col_lat = info_dataset["col_lat"].upper()
    col_lon = info_dataset["col_lon"].upper()
    col_fecha = info_dataset["col_fecha"].upper()

    #calculo las coordenadas validas
    coord_validas = (df[col_lat].notna() &df[col_lon].notna()).mean() * 100

    #calculo las fechas validas
    fechas_validas = pd.to_datetime(df[col_fecha],errors="coerce", utc=True).notna().mean() * 100
    #calculo los campos completos
    campos_completos = (df.notna().mean().mean()) * 100

    #retorno el diccionario de informacion
    return {
    "registros": total_registros,
    "coord_validas": round(coord_validas, 2),
    "fecha_valida": round(fechas_validas, 2),
    "campos_completos": round(campos_completos, 2)
    }


def crear_grafico(df_resumen):
    """Esta funcion crea un grafico en base a un dataframe de resumen para poder comparar las metricas de varios datasets"""

    fig, ax = plt.subplots(figsize=(10, 5))
    x = range(len(df_resumen))

    ax.bar(x,df_resumen["coord_validas"],width=0.25,label="Coord válidas")
    ax.bar([i + 0.25 for i in x],df_resumen["fecha_valida"],width=0.25,label="Fechas válidas")
    ax.bar([i + 0.50 for i in x],df_resumen["campos_completos"],width=0.25,label="Campos completos")
    ax.set_xticks([i + 0.25 for i in x])
    ax.set_xticklabels(df_resumen["dataset"])
    ax.set_ylabel("Porcentaje")
    ax.set_title("Comparación de datasets")
    ax.legend()
    ax.grid(axis="y")
    plt.tight_layout()

    return fig

#Aca terminan las funciones del ejercicio 3. E

#Funciones de eliminacion para el ejercicio 4. D
def eliminar_por_id(df, columna_id, valor):
    """Esta funcion eiminina todos los registros que se encuentren filtrando por un id dado de una columna dada, retorna una preview con todos los registros encontrados, y un dataset sin dichos registros """
    
    filtro = df[columna_id] == valor
    preview = df[filtro]
    df_resultado = df[~filtro]

    return preview, df_resultado


def eliminar_por_valores(df,columna,valores):
    """Esta funcion eiminina todos los registros que se encuentren filtrando por varios id dados de una columna dada, retorna una preview con todos los registros encontrados, y un dataset sin dichos registros """

    filtro = df[columna].isin(valores)
    preview = df[filtro]
    df_resultado = df[~filtro]

    return preview, df_resultado


def eliminar_por_condicion(df,columna,operador,valor):
    """Esta funcion eiminina todos los registros que cumplan cierta condicion, de una columna dada, retorna una preview con todos los registros encontrados, y un dataset sin dichos registros """
    #diccionario de operadores para usar facilmente
    operadores = {
        "==": df[columna] == valor,
        "!=": df[columna] != valor,
        ">": df[columna] > valor,
        ">=": df[columna] >= valor,
        "<": df[columna] < valor,
        "<=": df[columna] <= valor
    }

    filtro = operadores[operador]
    preview = df[filtro]
    df_resultado = df[~filtro]

    return preview, df_resultado

def obtener_info_datasets():
    datos_tabla = []
    
    for clave, info in DATASETS_INFO.items():
        # Obtengo las rutas
        ruta = info.get("PATH") 
        ruta_procesado = info.get("PATH_SALIDA")
        
        try:
            # Sacamos los datos del original
            datos = ruta.stat()
            # Obtenemos el tamaño y lo convertimos a MB
            en_bytes = datos.st_size
            en_mb = round(en_bytes / (1024 * 1024), 2) 
            
            # Verificamos si existe el procesado para sacar su fecha de modificación
            if ruta_procesado.exists():
                # Si el procesado existe, obtenemos su fecha de modificación y el nuevo tamaño
                datos_procesados = ruta_procesado.stat()
                en_bytes_procesados = datos_procesados.st_size
                en_mb = round(en_bytes_procesados / (1024 * 1024), 2)
                timestamp = datos_procesados.st_mtime
                fecha_mod = datetime.fromtimestamp(timestamp).strftime('%d/%m/%Y %H:%M:%S')
            else:
                # Si no existe el procesado, indicamos que no se han realizado modificaciones
                fecha_mod = "Sin modificaciones"

            # Agregamos la información a la lista para la tabla
            datos_tabla.append({
                "Nombre": info.get("nombre", "Desconocido"),
                "Tamaño (MB)": en_mb,
                "Última Modificación": fecha_mod
            })
            
        except FileNotFoundError:
            # Si el archivo original no se encuentra, agregamos una fila indicando el error
            datos_tabla.append({
                "Nombre": info.get("nombre", "Desconocido"),
                "Tamaño (MB)": "Archivo original no encontrado",
                "Última Modificación": "-"
            })
            
    return pd.DataFrame(datos_tabla)