from pathlib import Path
from datetime import datetime

#Ejercicio 7.B

def registrar_en_log(dataset_actual, operacion, cantidad, error = 0):
    # Defino el formato
    fecha = 1234 #Acá tengo que llamar a la función 7.A
    if error == 0:
     linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | {cantidad} registros\n"
    else:
       linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | 0 registros\n | ERROR"
    try:
        with open(Path('..')/"logs"/"operations.log", "a", encoding=dataset_actual["encoding"]) as f:
            f.write(linea)
    except FileNotFoundError:
        print("No se encontró la carpeta 'logs'.")


#D
def registrar_operacion(nombre, operacion, cant_registros):
    """
    fecha.
    nombre del dataset.
    tipo de operacion (INSERT, UPDATE, DELETE).
    cantidad de registros afectados.
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #Deberia ir la funcion 7.A
    
    try:
        with open(Path('..') / "logs" / "operations.log", "a", encoding="utf-8") as log:
            linea = f"[{timestamp}] {nombre} | {operacion} | {cant_registros}\n"
            log.write(linea)
    except FileNotFoundError:  #Se notifica el error si no ecuentra el archivo log
        print("No se encontró la carpeta 'logs'.")

