import csv
import pandas as pd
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


#Funciones de eliminacion para el ejercicio 4. D
def eliminar_por_id(df, columna_id, valor):
    """Esta funcion eiminina todos los registros que se encuentren filtrando por un id dado de una columna dada, retorna una preview con todos los registros encontrados, y un dataset sin dichos registros """
    
    filtro = df[columna_id].astype(str).str.strip() == str(valor).strip()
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
   # Diccionario que mapea el string del operador a una función lambda
    operadores = {
        "==": lambda d, col, val: d[col] == val,
        "!=": lambda d, col, val: d[col] != val,
        ">":  lambda d, col, val: d[col] > val,
        ">=": lambda d, col, val: d[col] >= val,
        "<":  lambda d, col, val: d[col] < val,
        "<=": lambda d, col, val: d[col] <= val
    }
    
    # Aplico la funcion lambda correspondiente pasandole los parametros
    filtro = operadores[operador](df, columna, valor)
    
    preview = df[filtro]
    df_resultado = df[~filtro]
    
    return preview, df_resultado

def porcentaje_columnas_df(df):
    """
    Calcula el porcentaje de valores vacíos por columna a partir de un DataFrame.
    """
    total_filas = len(df)
    porcentaje = {}
    
    for col in df.columns:
        vacios = df[col].isna().sum() + (df[col].astype(str).str.strip() == "").sum()
        porcentaje[col] = (vacios / total_filas) * 100 if total_filas > 0 else 0.0
    
    return porcentaje