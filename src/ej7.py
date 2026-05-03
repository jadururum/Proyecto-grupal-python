from pathlib import Path
from datetime import datetime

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
       linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | 0 registros\n | ERROR"
    try:
        with open(Path('..')/"logs"/"operations.log", "a", encoding=dataset_actual["encoding"]) as f:
            f.write(linea)
    except FileNotFoundError:
        print("No se encontró la carpeta 'logs'.")


# Ejercicio 7.D
def registrar_operacion(nombre, operacion, cant_registros):
    """
    fecha.
    nombre del dataset.
    tipo de operacion (INSERT, UPDATE, DELETE).
    cantidad de registros afectados.
    """

    timestamp = obtener_fecha_y_hora_actual()
    
    try:
        with open(Path('..') / "logs" / "operations.log", "a", encoding="utf-8") as log:
            linea = f"[{timestamp}] {nombre} | {operacion} | {cant_registros}\n"
            log.write(linea)
    except FileNotFoundError:  #Se notifica el error si no ecuentra el archivo log
        print("No se encontró la carpeta 'logs'.")

