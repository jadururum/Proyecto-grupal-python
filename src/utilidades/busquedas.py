import streamlit as st
import pandas as pd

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
    
    #cargo el datagrame y su clave
    df_filtrado = df.copy()
    clave_dataset = st.session_state.get("dataset_elegido")

    #defino la columna del pais segun el dataset
    if clave_dataset == 2:
        col_pais = "publishingCountry"
    else:
        col_pais = "country"

    #creo un diccionario con las funciones de filtros
    config_filtros = {
        "nombre": ("scientificName", lambda d, col, val: d[d[col].isin(val)]),
        "observador": ("recordedBy", lambda d, col, val: d[d[col].str.contains(val, case=False, na=False)]),
        "pais": (col_pais, lambda d, col, val: d[d[col].isin(val)])
    }

    #esta lista guarda los nombres de las columnas  que voy a filtrar
    columnas_a_limpiar = []
    
    for clave in filtros:
        #si la clave esta en el diccionario y el filtro no esta vacio
        if clave in config_filtros and filtros[clave]:
            nombre_columna = config_filtros[clave][0]
            #guardo el nombre de la columna
            columnas_a_limpiar.append(nombre_columna)

    #hago el dropna en las columnas que voy a filtrar
    if len(columnas_a_limpiar) > 0:
        df_filtrado = df_filtrado.dropna(subset=columnas_a_limpiar)

    #y aplico los filtros
    for clave in filtros:
        if clave in config_filtros and filtros[clave]:
            nombre_columna = config_filtros[clave][0]
            funcion_filtro = config_filtros[clave][1]
            valor = filtros[clave]
            
            #actualizo el df_filtrado con el resultado de la funcion lambda
            df_filtrado = funcion_filtro(df_filtrado, nombre_columna, valor)

    return df_filtrado