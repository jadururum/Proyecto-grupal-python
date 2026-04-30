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

