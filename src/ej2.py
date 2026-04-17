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
    indices = {} #Dictionary to save the results

    for indice, columna in enumerate(header):
        indices[columna] = indice

    return indices


#Ejercicio 2.I
def analizar_columna(dataset_actual, nombre:columna, tipo):
    """
    Según lo que reciba de la columna y su tipo devuelve ciertos valores
    - numeric: menor valor encontrado, mayor valor encontrado, promedio. 
    - coordinate:  menor valor encontrado, mayor valor encontrado. 
    - text: cantidad de caracteres del texto más corto encontrado, cantidad de caracteres del texto más largo encontrado
    """
    #Abro el dataset con los datos que me paso el programa principal
    with open (dataset_actual["PATH"], "r", encoding = (dataset_actual["encoding"])) as dataset:
        reader = csv.reader(dataset, delimiter = dataset_actual["separador"]) 
    
        header = next(reader)
        indices = return_index_position(header)
        
        #Verificar si la columna existe
        if nombre_columna not in indices:
            print(f"la columna '{nombre_columna}' no existe")
            return None
        
        indices = indices[nombre_columna]
        minimo = None
        maximo = None
        suma = 0
        cantidad = 0
        
        for fila in reader:
            valor = fila[indice]
        
            if tipo == "numeric":
                valor = fila[indice]
                if valor == "":
                    pass
                else:
                    valor = float(valor)
                    suma += valor
                    cantidad += 1
                    
                    if maximo is None or valor > maximo:
                        maximo = valor
                    if minimo is None or valor < minimo:
                        minimo = valor
                        
            elif tipo == "coordinate":
                if valor == "":
                    pass
                else:
                    valor = float(valor)
                    if minimo is None or valor < minimo:
                        minimo = valor
                    if maximo is None or valor > maximo:
                        maximo = valor

            elif tipo == "text":
                if tipo == "":
                    pass
                else:
                    largo = len(valor)
                    if minimo is None or largo < minimo:
                        minimo = largo
                    if maximo is None or largo > maximo:
                        maximo = largo
                        
        if tipo == "numeric":
            promedio = suma / cantidad if cantidad > 0 else None
            return {"min": minimo, "max" : maximo, "promedio":promedio}
        if tipo == "coordinate":
            return {"min": minimo, "max":maximo}
        if tipo == "text":
            return {"texto min": minimo, "texto max": maximo}


