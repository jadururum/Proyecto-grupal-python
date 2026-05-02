import csv
# Este modulo imprime las diez primeras filas del dataset
# Ejercicio 2. A
def printDiez(dataset_actual):
    """
    Funcion printDiez recibe la informacion de un dataset e imprime sus primeras 10 filas en terminal
    No retorna nada
    """
    #Abro el dataset con los datos que me paso el programa principal
    try:
     with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))
        for i, row in enumerate(csv_reader):
            #repito las primeras 10 filas del dataset
            if i >= 10:
             break
        # Esto alinea cada columna a la izquierda con 20 espacios y las imprime
            print("|".join(f"{col:<20}" for col in row))
    except FileNotFoundError:
        print(f"Error: Archivo {dataset_actual["PATH"]} no encontrado")
    except Exception as e:
        print(f"Error: {e}")
#Este modulo imprime todas las columnas del dataset
# Ejercicio 2. B
def getColumnas(dataset_actual):
    """
    Funcion getColumnas recibe la informacion de un dataset y retorna una lista con todas las columnas del dataset, los encabezados
    """
    #Abro el dataset con los datos que me paso el programa principal
    try:
     with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = list(csv.reader(dataset, delimiter=(dataset_actual["separador"])))
    #devuelvo las columnas
     return csv_reader[0]
    except FileNotFoundError:
        print(f"Error: Archivo {dataset_actual["PATH"]} no encontrado")
    except Exception as e:
        print(f"Error: {e}")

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
    """
        funcion columnas_valores_null recibe la informacion de un dataset y retorna una lista con los nombres de las columnas que tienen todos sus valores nulos o vacios
    """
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
    """
        funcion porcentaje_columnas toma los datos de un dataset y retorna un diccionario con el porcentaje de campos vacios que tiene cada columna del dataset
    """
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
    """
    funcion que recibe el nombre de una columna, un diccionario de las columnas de un dataset y la informacion de dicho dataset
    retorna la cantidad de valores distintos que tiene dicha columna del dataset, o -1 en caso de que la columna no exista
    """
    #Si la columna no existe en el dataset, imprimo y salgo
    if not columna in diccionario:                                          
        print("La columna que ingreso no existes en el dataset actual.")
        return -1
    #Tomo la posicion en la que se encuentra la columna dentro del dataset
    pos = diccionario[columna]

    valores = set()
    #abro el dataset y agrego el valor al set, si es que no se encuentra ya. Por lo que solo tengo valores distintos en el mismo
    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        for row in csv_reader:
            valores.add(row[pos])
    #retorno la longitud de mi set, o sea, de los valores distintos que tiene la columna
    return len(valores)
    

# Ejercicio 2.H
def frecuencia_de_valores(columna, diccionario, dataset_actual):
    """
    Funcion que recibe el nombre de una columna, un diccionario de las columnas de un dataset y la informacion de dicho dataset
    """
    #si la columna no esta en el dataset, salgo
    if not columna in diccionario:
        print("La columna que ingreso no existes en el dataset actual.")
        return {}
    #guardo la posicion de la columna
    pos = diccionario[columna]
    #diccionario para guardar los valores y sus contadores
    valores = {}
    #abro el dataset y lo recorro
    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        for row in csv_reader:
            #si el valor ya esta en mi diccionario, sumo 1 al contador
            if row[pos] in valores:
                valores[row[pos]] += 1
            #sino, lo agrego y comienzo el contador en 1
            else:
                valores[row[pos]] = 1
#retorno el diccionario con los valores y sus contadores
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

def columnas_completamente_nulas(dataset_actual):
    """
    Retorna una lista de columnas donde todos
    los registros son nulos
    """
    #llamo a la funcion implementada anteriormente para saber que columnas estan vacias
    porcentajes = procentaje_columnas(dataset_actual) 
    #lista de columnas vacias
    columnas_nulas = []
    for columna, porcentaje in porcentajes.items():
        if porcentaje == 100:
            #si la columna esta vacia, la agrego a la lista
            columnas_nulas.append(columna)
    
    return "No tiene columnas vacias" if len(columnas_nulas) == 0 else columnas_nulas
    
    