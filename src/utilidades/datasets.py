import csv
import pandas as pd
import streamlit as st
from datetime import datetime
from constantes import DATASETS_INFO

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

def cargar_dataset(dataset_actual):
    """
    Recibe el nombre del dataset y lo carga como DataFrame de pandas (si no existe el procesado, carga el original)
    """
    info = DATASETS_INFO[dataset_actual]
    path = info["PATH_SALIDA"] if info["PATH_SALIDA"].exists() else info.get("PATH")
    df = pd.read_csv(
        path,
        sep=info["separador"],
        encoding=info["encoding"]
    )
    return df

def obtener_info_datasets():
    """
    Genera un DataFrame con el estado, tamaño (en MB) y fecha de modificación de los datasets.
    Lee la configuración de la variable global `DATASETS_INFO`. Prioriza la 
    información del archivo procesado; si no existe, utiliza los datos del 
    archivo original o reporta si no fue encontrado.
    """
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
