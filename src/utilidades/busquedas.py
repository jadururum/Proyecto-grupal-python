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