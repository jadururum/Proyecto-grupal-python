import pandas as pd
import matplotlib.pyplot as plt

from constantes import DATASETS_INFO

def obtener_datasets():
    """Esta funcion retorna la informacion de los datasets originales y los procesados, por separado, para poder acceder a los mismos de forma independiente"""

    datasets = []

    for _, info in DATASETS_INFO.items():

        datasets.append({
            "nombre": info["nombre"],
            "tipo": "Original",
            "path": info["PATH"],
            "info": info
        })

        datasets.append({
            "nombre": info["nombre"],
            "tipo": "Procesado",
            "path": info["PATH_SALIDA"],
            "info": info
        })

    return datasets

def calcular_metricas(df, info_dataset):
    """Esta funcion calcula las metricas (porcentajes) de cada dataset y retorna un diccionario con esas metricas
    Recibe un dataframe normalizado, y la informacion de dicho dataset para poder procesarlo"""
    total_registros = len(df)

    #normalizo la informacion
    col_lat = info_dataset["col_lat"]
    col_lon = info_dataset["col_lon"]
    col_fecha = info_dataset["col_fecha"]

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