from pathlib import Path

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
from datetime import datetime

def registrar_operacion(id_registro, operacion, estado, detalle=""):
    """
    Ejercicio 7.D: Registra las operaciones en el archivo operations.log.
    id_registro: El ID del dato afectado.
    operacion: 'Actualización', 'Busqueda', etc.
    estado: 'Éxito' o 'Fallo'.
    detalle: Mensaje adicional (ej: el error de validación).
    """
    archivo_log = "logs/operations.log" # Asegúrate de que la carpeta exista
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Usamos modo "a" (append) para agregar al final sin borrar lo anterior
    with open(archivo_log, "a", encoding="utf-8") as log:
        linea = f"[{timestamp}] ID: {id_registro} | Op: {operacion} | Estado: {estado} | Detalle: {detalle}\n"
        log.write(linea)

