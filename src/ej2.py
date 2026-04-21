import csv
# Este modulo imprime las diez primeras filas del dataset
# Es el ejercicio 2. A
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
# Ejercicio 2. B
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

# Ejercicio 2.D
def return_total_records(dataset_actual):
    """
    Recibe el dataset seleccionado y devuelve
    la cantidad de registros que hay en el
    dataset.
    """
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        next(csv_reader) # Me salto el encabezado
        
        return sum(1 for fila in csv_reader)

# Ejercicio 2.E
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
    

# Ejercicio 2 F
def procentaje_columnas(dataset_actual) :
    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        header = next(csv_reader)     

        columnas = {}   #hago un diccionario que cuenta la cantidad de registros vacios por columna
        for col in header:
            columnas[col] = 0 # lo inicializo en 0
        
        total_filas = 0 #contador de filas totales del archivo

        #recorro las filas y columnas
        for fila in csv_reader :
            total_filas += 1
            for num,valor in enumerate(fila):
                if valor.strip() == "" : #si el valor es nulo/vacio
                    columnas [header[num]] += 1   #incremento el contador

        #calculo el porcentaje
        porcentaje = {} #diccionario en el cual almacenare el porcentaje de cada columna

        for col in header :
            if total_filas > 0 :
                porcentaje [col] = (columnas[col] / total_filas) * 100
            else :
                porcentaje[col] = 0.0

        return porcentaje
        
# Ejercicio 2.G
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
    

# Ejercicio 2.H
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

# Ejercicio 2.I
def analizar_columna(dataset_actual, nombre_columna, tipo):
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
        
        indice = indices[nombre_columna]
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
                if valor == "":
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
        
#2J:
"""
Retorna una lista de columnas donde todos
los registros son nulos
"""

def columnas_completamente_nulas(dataset_actual):
    porcentajes = procentaje_columnas(dataset_actual) 
    columnas_nulas = []
    
    for columna, porcentaje in porcentajes.items():
        if porcentaje == 100:
            columnas_nulas.append(columna)
            
    return "No tiene columnas vacias" if len(columnas_nulas) == 0 else columnas_nulas
    
    