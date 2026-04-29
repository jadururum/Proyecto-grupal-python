from pathlib import Path

#Ejercicio 7.B

def registrar_en_log(dataset_actual, operacion, cantidad):
    # Defino el formato
    fecha = 1234 #Acá tengo que llamar a la función 7.A
    linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | {cantidad} registros\n"
    
    try:
        with open(Path('..')/"logs"/"operations.log", "a", encoding=dataset_actual["encoding"]) as f:
            f.write(linea)
    except FileNotFoundError:
        print("No se encontró la carpeta 'logs'.")

