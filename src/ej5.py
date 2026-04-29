import csv
#A
def busqueda_multicriterio(dataset_actual, filtros):
    lista = []

    with open(dataset_actual["PATH"], "r",  encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.DictReader(dataset, delimiter=dataset_actual["separador"])

        header = csv_reader.fieldnames                                                              #Lista con los nombres de los registros del dataset
        
        traductor, errores = existen_las_columnas(list(filtros.keys()), header)                       #Se le pasa una lista con los nombres de los registros ingresados y del dataset

        if errores:                                                                                 #Si se ingreso el nombre de una columna que no esta.
            print(f"Error: Las siguientes columnas no existen en el dataset {errores}")             #Se muestra cuales son.
            return []
        
        for fila in csv_reader:                 
            coincide_todo = True

            for col, val in filtros.items():
                col = col.lower().strip()

                if fila[col] != str(filtros[col]):                                                  #Si el valor no coincide con el buscado este no se agrega a la lista
                    coincide_todo = False
                    break
            
            if coincide_todo:                                                                   
                lista.append(fila)

    return lista

def existen_las_columnas(columnas, header):
    mapa_header = {col.lower().strip(): col for col in header}                                      #Pone en minuscula a los nombres de los registros del dataset y elimina espacios

    traductor = {}
    columnas_invalidas = []

    for col in columnas:
        col_limpia = col.lower().strip()

        if col_limpia in mapa_header:                                                               #Si el nombre del registro ingresado esta en el dataset
            traductor[col] = mapa_header[col_limpia]                                                #Clave = nombre del registro ingresado, Valor = nombre normalizado
        else:
            columnas_invalidas.append(col)                                                          #Sino se agrega a una lista con los nombre de registros no encontrados

    return traductor, columnas_invalidas





#D
#def validacion_de_cambios(dataset_actual, id, columna, nuevo_valor):