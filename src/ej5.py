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


#Ejercicio 5B
#Esta funcion recibe todo lo necesario para poder actualizar un campo de un registro del dataset actual
#y claramente lo actualiza, por ahora no hace todas las verificaciones necesarias
def actualizar_un_campo (dataset_actual, id_a_buscar, valor_id, columna_a_buscar, valor_nuevo):
    try:
      #abro el dataset como lectura, y el nuevo como escritura
      with open(dataset_actual["PATH"], "r",encoding=dataset_actual["encoding"]) as entrada:
        with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"]) as salida:
            reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
            writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
            # por cada fila leo y veo si es el registro que necesito
            writer.writeheader()
            for fila in reader:
                 if fila[id_a_buscar] == (valor_id):
                  #si es quien busco, lo copio y reemplazo el valor que quiero cambiar
                  fila[columna_a_buscar] = valor_nuevo
                #de cualquier modo escribo en el archivo nuevo
                 writer.writerow(fila)
    except FileNotFoundError:
       print(f"No se encontro el archivo {dataset_actual["PATH"]}")
    except Exception as e:
     print(f"Error: {e}")

#Ejercicio 5C
#IDEM 5B, pero actualiza varios campos del mismo registro en vez de solo uno
#Los recibe como un diccionario, por eso trabaja con el dataset como diccionario
def actualizar_multiples_campos(dataset_actual, id_a_buscar, valor_id, campos_a_actualizar):
     try:
        #abro ambos archivos, el dataset original y el que voy a terminar procesando
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as entrada:
            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as salida:

                reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
                writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
                #escribo el header
                writer.writeheader()
                #recorro las filas del dataset original, si encuentro el id que busco
                for fila in reader:
                    if fila[id_a_buscar] == valor_id:
                        # actualizo todos los campos de dicho id
                        for columna, nuevo_valor in campos_a_actualizar.items():
                            fila[columna] = nuevo_valor
                    #y de cualquier manera escribo esa fila en el archivo nuevo
                    writer.writerow(fila)
     except FileNotFoundError:
       print(f"Error: El archivo {dataset_actual["PATH"]} no existe")

     except Exception as e:
        print(f"Error: {e}")


#D
#def validacion_de_cambios(dataset_actual, id, columna, nuevo_valor):