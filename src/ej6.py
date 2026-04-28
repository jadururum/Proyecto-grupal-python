import csv 
from pathlib import Path

#ejercicio B

def eliminar_registros_por_valores(dataset_actual, columna_objetivo, valores_a_eliminar):
    # creo un nuevo dataset el cual sera almacenado en la carpeta processed_datsets
    #este nuevo dataset copiara los datos del original, pero solo los que cumplan con la condicion

    # Construyo el nombre del archivo de salida a partir del original
    nombre_nuevo = dataset_actual["PATH"].stem + "_filtrado.csv"   #creo el nuevo nombre del datset copiado
    ubicacion = Path("processed_datasets") / nombre_nuevo          #guardo la ruta donde sera almacenado el mismo

    # Abro el archivo original para lectura
    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
        # Dentro de ese bloque, abro el nuevo archivo para escritura
        with open(ubicacion, "w", encoding=dataset_actual["encoding"], newline="") as nuevo:
            
            reader = csv.DictReader(original, delimiter=dataset_actual["separador"])   #lector 
            writer = csv.DictWriter(nuevo, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"]) #escritor del nuevo con los headers del original
            
            # Escribo el header en el nuevo archivo
            writer.writeheader()
            
            # Recorro fila por fila
            for fila in reader:
                #elimino los que estan dentro de la lista de valores pasada por el usuario, dentro de la columna indicada
                if fila[columna_objetivo] not in valores_a_eliminar:     
                    writer.writerow(fila)