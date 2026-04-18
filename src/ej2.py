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
    Recibe la lista del header(encabezado) que retorna la función
    "getColumnas" y devuelve un diccionario con el índice de
    las columnas.
    """
    indices = {} # Diccionario para guardar los resultados.
    for indice, columna in enumerate(header):
        indices[columna] = indice

    return indices


#ejercicio 2.E
def columnas_valores_nul(dataset_actual):
    columnas = set() #conjunto para anotar las columnas con valores nulos, y que estas no se repitan
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        header = next(csv_reader)  #me guardo los nombres de cada columna

        for fila in csv_reader : #recorro fila las  filas
            for num,valor in  enumerate(fila):  #recorro cada columna de cada fila
               if valor.strip() == "": #si el valor de esa columna es nulo/vacio
                  columnas.add(header[num])  #agrego esa columna al anotador
            if len(columnas) == len(header) :   #si en todas las columnas encontre un valor nulo, dejo de buscar
                break
        
        return  list(columnas)  #transformo ese conjunto en una lista (me parecia mejor retornar una lista) 
                
#---------------------------------------------------------------------------------------------------------------------

#G
def cant_valores_distintos(columna, diccionario, dataset_actual):
    if not columna in diccionario:                                          
        print("La columna que ingreso no existes en el dataset actual.")
        return -1
    
    pos = diccionario[columna]

    valores = set()

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(csv_reader)
        for row in csv_reader:
            valores.add(row[pos])
    
    return len(valores)
    

#H
def frecuencia_de_valores(columna, diccionario, dataset_actual):
    if not columna in diccionario:
        print("La columna que ingreso no existes en el dataset actual.")
        return {}

    pos = diccionario[columna]

    valores = {}

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(csv_reader)
        for row in csv_reader:
            if row[pos] in valores:
                valores[row[pos]] += 1
            else:
                valores[row[pos]] = 1

    return valores
