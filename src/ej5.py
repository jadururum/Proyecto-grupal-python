import csv
from ej3 import validar_rango_geo, validar_fecha, validar_incertidumbre_metros, posee_lat_lon, coordenadas_en_rango

#A
def busqueda_multicriterio(dataset_actual, filtros):
    """
    Busca en el dataset columnas con datos espesificos y los retorna en una lista
    """
    lista = []

    with open(dataset_actual["PATH"], "r",  encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.DictReader(dataset, delimiter=dataset_actual["separador"])

        traductor, errores = existen_las_columnas(list(filtros.keys()), csv_reader.fieldnames)  #Se le pasa una lista con los nombres de los registros ingresados y del dataset

        #Se muestra que columnas (ingresadas por el usuario) no se encontraron y retorna una lista vacia.
        if errores:                                                                                 
            print(f"Error: Las siguientes columnas no existen en el dataset {errores}")             
            return []
        
        for fila in csv_reader:                 
            coincide_todo = True
            for col, val in filtros.items():
                col_buscado = traductor[col]
                #Si un valor no coincide con el buscado, se detiene y sigue con la otra fila
                if fila[col_buscado] != str(val):                                                  
                    coincide_todo = False
                    break
            if coincide_todo:                                                                   
                lista.append(fila)

    return lista

def existen_las_columnas(columnas, header):
    """
    Retorna un diccionario con las columnas encontradas y un lista con las que no encontro
    """
    #Pone en minuscula a los nombres de los registros del dataset y elimina espacios
    mapa_header = {col.lower().strip(): col for col in header}                                      

    traductor = {}
    columnas_invalidas = []

    for col in columnas:
        col_limpia = col.lower().strip()
        #Si el nombre del registro ingresado esta en el dataset se agrega al traductor
        if col_limpia in mapa_header:                                                               
            traductor[col] = mapa_header[col_limpia]  #Clave = nombre del registro ingresado, Valor = nombre normalizado
        #Sino se agrega a una lista con los nombre de registros no encontrados
        else:
            columnas_invalidas.append(col)  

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
                    #Se actualiza si el campos es valido y registra la actulizacion
                    es_valido, msj = validacion_de_cambios(dataset_actual, fila, {columna_a_buscar : valor_nuevo})
                    if es_valido:
                        fila.update({columna_a_buscar : valor_nuevo})
                        registrar_operacion(dataset_actual["nombre"], "UPDATE", 1)

                    print(msj)  #Imprime si se pudo hacer la actualizacion o no.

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
                        #Se actualiza si todos sus campos son validos y registra la actulizacion
                        es_valido, msj = validacion_de_cambios(dataset_actual, fila, campos_a_actualizar)
                        if es_valido:
                            fila.update(campos_a_actualizar)
                            registrar_operacion(dataset_actual["nombre"], "UPDATE", len(list(campos_a_actualizar.keys())))

                        print(msj)  #Imprime si se pudo hacer la actualizacion o no.

                    #y de cualquier manera escribo esa fila en el archivo nuevo
                    writer.writerow(fila)
     except FileNotFoundError:
       print(f"Error: El archivo {dataset_actual["PATH"]} no existe")

     except Exception as e:
        print(f"Error: {e}")


#D
def validacion_de_cambios(dataset_actual, fila, cambios):    
    """
    Aplica las validacion de valores y consistencias.
    Retorna si es valido o no. Si no es valido retorna su error.
    """
    nueva_fila = fila.copy()
    nueva_fila.update(cambios)

    #Validacion de valores correctos
    for columna, nuevo_valor in cambios.items():
        if columna in ["decimalLatitude", "latitudeDecimal", "decimalLongitude", "longitudeDecimal"]:  #A
            es_valido, error = validar_rango_geo(columna, nuevo_valor)
        elif columna in dataset_actual["atributos_fecha"]:  #C
            es_valido, error = validar_fecha(nuevo_valor, dataset_actual["formato_fecha"])        
        elif columna == "coordinateUncertaintyInMeters":  #F
            es_valido, error = validar_incertidumbre_metros(nuevo_valor)
        #E
        #Validar countryCode

        if not es_valido: 
            return False, error

    #Buscar latitud y longitud
    lat = next(x for x in list(nueva_fila.keys()) if x in ["decimalLatitude", "latitudeDecimal"])
    lon = next(x for x in list(nueva_fila.keys()) if x in ["decimalLongitude", "longitudeDecimal"])

    #Validacion de consistencias
    valido, error = posee_lat_lon(nueva_fila[lat], nueva_fila[lon])  #B
    if not valido: return False, error

    valido, error = coordenadas_en_rango(nueva_fila[lat], nueva_fila[lon])  #H
    if not valido: return False, error

    return True, "Los cambios son validos."