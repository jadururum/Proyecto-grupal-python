import csv
#Este modulo imprime las diez primeras filas del dataset
#Es el ejercicio 2. A
def printDiez(dataset_actual):
    #Abro el dataset con los datos que me paso el programa principal
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))
        for i, row in enumerate(csv_reader):
            #repito las primeras 10 filas del dataset
            if i >= 10:
             break
        # Esto alinea cada columna a la izquierda con 20 espacios y las imprime
            print("|".join(f"{col:<20}" for col in row))

#Este modulo imprime todas las columnas del dataset
#Es el ejercicio 2. B
def getColumnas(dataset_actual):
    #Abro el dataset con los datos que me paso el programa principal
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = list(csv.reader(dataset, delimiter=(dataset_actual["separador"])))
    #devuelvo las columnas
    return csv_reader[0]
#aca lo malo es que no es particularmente eficiente ya que cargo todo el dataset a la memoria ram, se deberia optimizar eventualmente

# Ejercicio 2.C
def return_index_position(header: list):
    """
    Recibe la lista del header(encabezado) de un dataset
    y devuelve un diccionario con el índice de
    las columnas.
    """
    indices = {} # Diccionario para guardar los resultados.
    for indice, columna in enumerate(header):
        indices[columna] = indice

    return indices

