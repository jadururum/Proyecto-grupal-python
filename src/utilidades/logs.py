from datetime import datetime
from pathlib import Path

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