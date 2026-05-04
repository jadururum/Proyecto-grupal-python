import csv
from datetime import datetime
from src.validaciones_individuales import validar_fecha, validar_incertidumbre_metros, validad_latitud, validad_longitud, posee_lat_lon, validar_rango_geo, coordenadas_en_rango
from constantes import CODIGOS_PAISES
from src.utilidades import return_index_position, return_total_records

# Ejercicio 3.A
#Procesar
def detectar_errores_geograficos(dataset_actual):
    """
    Procesa las columnas latitud y longitud de un dataset.
    Retorna un contador de los registros invalidos y una lista de registros incorrectos.
    """

    contador_invalidos = 0                                                                                                                    
    registros_incorrectos = []                                                                                                                      

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.DictReader(dataset, delimiter=dataset_actual["separador"])

        #Toma el primer elemento que cumpla la condicion.
        col_latitud = next(x for x in csv_reader.fieldnames if x in ["decimalLatitude", "latitudeDecimal"])
        col_longitud = next(x for x in csv_reader.fieldnames if x in ["decimalLongitude", "longitudeDecimal"])

        for fila in csv_reader:
            es_valido_lat, error_lat = validar_rango_geo(col_latitud, fila[col_latitud])
            es_valido_lon, error_lon = validar_rango_geo(col_longitud, fila[col_longitud])

            #Ingresa si una de las coordenadas es invalido o incorrecto.
            if not es_valido_lat or not es_valido_lon:
                contador_invalidos += 1
                registros_incorrectos.append(fila)

    return contador_invalidos, registros_incorrectos
#Validar

# Ejercicio 3.B 
def analizar_coordenadas(dataset_actual):
    """
    Analiza las coordenadas de un dataset, detectando si son nulas o si están fuera de rango.
    Retorna un diccionario con el id del registro y el motivo por el cual la coordenada es inválida.
    """
    registros = {} #diccionario donde almacenare el numero de registro y la coordenada que falta en el mismo

    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        header = next(csv_reader)

        #me guardo las posiciones de las columnas que quiero analizar
        pos_latitud = header.index("decimalLatitude") if "decimalLatitude" in header else header.index("latitudeDecimal")
        pos_longitud = header.index("decimalLongitude") if "decimalLongitude" in header else header.index("longitudeDecimal")
        pos_id = header.index("id") if "id" in header else header.index("gbifID")

        #recorro cada registro
        for fila in csv_reader :
            id = fila[pos_id].strip() 
            latitud = fila[pos_latitud].strip()     #tomo lo que hay en las columnas que quiero analizar
            longitud = fila[pos_longitud].strip()   #uso .strip() para asegurarme de que los valores vacíos con espacios también se detecten como nulos

            #veo si ese registro posee alguna de las condiciones 
            cumple, mensaje = posee_lat_lon(latitud,longitud)

            if(not cumple ) :
                registros[id] = mensaje  #si cumple con alguna de las condiciones lo agrego al diccionario
            
            
    return registros

# Ejercicio 3.C
def detector_fechas_invalidas(dataset_actual):
    """
    Detecta si un string es una fecha con formato inválido, no real
    o posterior al año actual, usando la libreria datetime.
    """
    fechas_inv_por_columna = {}
    año_actual = datetime.now().year

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(csv_reader)
        
        # Obtenemos índices de los atributos con fechas
        indices_de_atributos_fechas = [header.index(c) for c in dataset_actual["atributos_fechas"]]

        # Obtengo el ID para poder identificar los registros con fechas inválidas
        pos_id = header.index("id") if "id" in header else header.index("gbifID")
        formato_fecha = dataset_actual["formato_fecha"] # Obtengo el formato de fecha del dataset
        # Recorro
        for fila in csv_reader:
            id_registro = fila[pos_id].strip() # Obtenemos el ID del registro para identificarlo en caso de error
            
            for i in indices_de_atributos_fechas:
                nombre_columna=header[i]
                valor_celda = fila[i].strip()
                
                es_valida,motivo = validar_fecha(valor_celda, formato_fecha)
                
                if not es_valida:
                    if nombre_columna not in fechas_inv_por_columna:
                        fechas_inv_por_columna[nombre_columna] = []

                    fechas_inv_por_columna[nombre_columna].append(f"ID: {id_registro} - {valor_celda} ({motivo})")
                    
    return fechas_inv_por_columna

# Ejercicio 3.D
def detectar_registros_con_id_repetidos(dataset_actual):
    """
    Detecta registros con IDs repetidos en un dataset.
    Retorna un conjunto con los IDs que se repiten en el dataset.
    """
    ids_vistos = set() #conjunto para almacenar los ids unicos
    ids_repetidos = set() #conjunto para almacenar los ids repetidos
    #contador_repetidos = 0 #contador de ids repetidos
    
    #abrimos el dataset y recorremos cada fila
    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(reader)

        # Buscamos la posición de la columna de id o gbifID
        columna_buscada = "id" if "id" in header else "gbifID"
        idx_id = header.index(columna_buscada)
        
        #recorremos cada fila y verificamos si el id ya fue visto
        for fila in reader:
            id_actual = fila[idx_id].strip() # Obtenemos el id actual y eliminamos espacios en blanco
            
            if id_actual in ids_vistos:
                ids_repetidos.add(id_actual) # Si el id ya lo vimos antes, lo guardamos en el conjunto de ids repetidos
               # contador_repetidos += 1 # Incrementamos el contador de ids repetidos
            else:
                ids_vistos.add(id_actual) # Si no vimos el id antes lo guardamos en el conjunto de ids vistos
        
        return ids_repetidos
            

# Ejercicio 3.E
def country_codes_invalidos (dataset_actual):
    """
    Detecta registros con country codes inválidos en un dataset.
    Retorna una lista con los IDs de los registros que tienen country codes inválidos.
    """
    lista_invalidos = []
    #solo sigo con la funcion si el dataset que abri es iNaturalist, el unico que tiene el campo countryCode
    if dataset_actual["nombre"] == "iNaturalist":
      try:
         #recorro todo el dataset y comparo el countryCode de cada registro con la lista de todos los countryCode validos
         with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
                csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
                header = next(csv_reader)
                #me guardo las posiciones donde estan el countryCode y el id en el dataset
                idx_country = header.index("countryCode")
                idx_id = header.index("id")
                #Recorro las filas y verifico, si el codigo de pais no es valido lo agrego a mi lista
                for fila in csv_reader:
                     if fila[idx_country].strip() not in CODIGOS_PAISES:
                       lista_invalidos.append(fila[idx_id])
      #solo manejo la excepcion de filenotfound, la unica que puede pasar segun entiendo
      except FileNotFoundError:
         print("Error: Archivo no encontrado")
      #en otro caso imprimo que hubo un error 
      except Exception as e:
         print(f"Error: {e}")
    return lista_invalidos

# Ejercicio 3.F
#Procesar
def analizar_calidad_incertidumbre(dataset_actual):
    """
    Procesa la columna 'coordinateUncertaintyInMeters' de un dataset.
    Retornar un contador de registro invalido y lista de registros incorrectos.
    """
    contador_invalidos = 0
    registro_incorrectos = []

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.DictReader(dataset, delimiter=dataset_actual["separador"])

        #Verifica que exista la culumna.
        if "coordinateUncertaintyInMeters" in csv_reader.fieldnames:
            for fila in csv_reader:
                es_valido, error = validar_incertidumbre_metros(fila["coordinateUncertaintyInMeters"])
                
                if not es_valido:
                    contador_invalidos += 1
                    registro_incorrectos.append(fila)
    
    return contador_invalidos, registro_incorrectos
#Validar

# Ejercicio 3.G
def generar_resumen_calidad(dataset_actual):
    """
    Genera un resumen de calidad de datos para un dataset, incluyendo el total de registros, cantidad de coordenadas inválidas, 
    fechas inválidas, IDs repetidos y registros con información taxonómica incompleta.
    Retorna un diccionario con el resumen de calidad y un reporte formateado.
    """
    COLUMNAS_TAXONOMICAS = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]
    resumen = {}
    resumen["total_registros"] = return_total_records(dataset_actual) #Función del ej2 
    
    # Desmpaquetar valores de verificar_latitude_longitude
    contador, lista  = detectar_errores_geograficos(dataset_actual) 
    resumen["coordenadas_invalidas"] = contador
    
    # Fechas inválidas
    fechas = detector_fechas_invalidas(dataset_actual) 
    total_fechas_invalidas = sum(len(lista) for lista in fechas.values()) # Sumo la cantidad de fechas inválidas por cada columna
    resumen["fechas_invalidas"] = total_fechas_invalidas
    
    # Registros con id repetidos
    resumen["ids_repetidos"] = len(detectar_registros_con_id_repetidos(dataset_actual)) #Función del ej3D
    
    # Registros con info Taxonomica incompleta
    contador_taxonomia_incompleta = 0
    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(reader)
        
        indices = return_index_position(header) #

        for fila in reader:
            for columna in COLUMNAS_TAXONOMICAS:
                if columna in indices and fila[indices[columna]].strip() == "":
                    contador_taxonomia_incompleta += 1
                    break # Si encontramos una columna taxonómica vacía, no necesitamos seguir revisando esa fila  
        
    resumen["taxonomia_incompleta"] = contador_taxonomia_incompleta
    
    reporte = f""" 
    === RESUMEN DE CALIDAD DE DATOS ===
    Total de registros: {resumen['total_registros']}
    Registros con coordenadas inválidas: {resumen['coordenadas_invalidas']}
    Registros con fechas inválidas: {resumen['fechas_invalidas']}
    Registros con IDs repetidos: {resumen['ids_repetidos']}
    Registros con información taxonómica incompleta: {resumen['taxonomia_incompleta']}    
    """
    resumen["reporte"] = reporte
    
    return resumen


# Ejercicio 3.H 
def validar_coordenadas(dataset_actual):
    """
    Valida las coordenadas de un dataset, verificando que no estén vacías y que estén dentro de los rangos geográficos válidos.
    Retorna un diccionario con el id del registro y el motivo por el cual la coordenada es inválida.
    """
    registros = {} #aca guardo el numero de registro y si son validas su latitud y longitud

    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))
        
        header = next(csv_reader)

        #me guardo las posiciones de las columnas que quiero analizar
        pos_latitud = header.index("decimalLatitude") if "decimalLatitude" in header else header.index("latitudeDecimal")
        pos_longitud = header.index("decimalLongitude") if "decimalLongitude" in header else header.index("longitudeDecimal")
        pos_id = header.index("id") if "id" in header else header.index("gbifID")

        for fila in csv_reader :
            id = fila[pos_id].strip()
            latitud = fila[pos_latitud].strip()     #tomo lo que hay en las columnas que quiero analizar
            longitud = fila[pos_longitud].strip()   #uso .strip() para asegurarme de que los valores vacíos con espacios también se detecten como nulos

            #valido los datos
            # solo valido si no están vacíos
            if latitud != "" and longitud != "":
                lat = float(latitud)
                lon = float(longitud)

                mensaje = coordenadas_en_rango(lat,lon)[1]
                registros [id] = mensaje
            

        return registros
    
# Ejercicio 3.I

# Agrupo validaciones latitud
def agrupar_validaciones_latitud(dataset_actual):
    """
    Agrupa todas las lógicas de validación para latitud.
    """
    errores_latitud = {} # Creo un diccionario para guardar los registros y su motivo de error

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(csv_reader)
        
        # Obtengo índices
        indices = return_index_position(header) # Función del ej2.C
        pos_id = indices.get("id")
        pos_latitud = indices.get("decimalLatitude") or indices.get("latitudeDecimal")

        for fila in csv_reader:
            id_registro = fila[pos_id].strip()
            valor_latitud = fila[pos_latitud].strip()

            # Llamamos a la función de validación de latitud
            es_valida, motivo = validad_latitud(valor_latitud)
            
            if not es_valida:
                errores_latitud[id_registro] = motivo
    
    return errores_latitud
              
# Agrupo validaciones longitud
def agrupar_validaciones_longitud(dataset_actual):
    """
    Agrupa todas las lógicas de validación para longitud.
    """
    errores_longitud = {} # Creo un diccionario para guardar los registros y su motivo de error.

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])
        header = next(csv_reader)
        
        # Obtengo índices
        indices = return_index_position(header) # Función del ej2.C
        pos_id = indices.get("id")
        pos_longitud = indices.get("decimalLongitude") or indices.get("longitudeDecimal")

        for fila in csv_reader:
            id_registro = fila[pos_id].strip()
            valor_longitud = fila[pos_longitud].strip()

            # Llamamos a la función de validación de longitud
            es_valida, motivo = validad_longitud(valor_longitud)

            if not es_valida:
                errores_longitud[id_registro] = motivo

    return errores_longitud









