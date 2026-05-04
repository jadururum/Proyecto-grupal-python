import csv
from datetime import datetime
from src.ej2 import return_index_position 
from src.ej2 import return_total_records
from constantes import CODIGOS_PAISES, LAT, LON, LAT_MIN, LAT_MAX, LON_MIN, LON_MAX


#A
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
def validar_rango_geo(columna, valor):
    """
    Valida que los registros de coordenadas sean de valor numerico y que esten en rango. Devuelve True y un str vacio.
    Caso contrario devuelve False y el tipo de error.
    """
    try:
        num = float(valor)
    except (ValueError, TypeError):  #Da error si la coordenada no era numerica.
        return False, "Error: el valor ingresado no es de tipo numerico."

    #Verica que este en rango.
    if columna in ["decimalLatitude", "latitudeDecimal"]:
        if not (LAT["MIN"] <= num <= LAT["MAX"]):
            return False, "Error: el valor ingresado no esta en rango"

    elif columna in ["decimalLongitude", "longitudeDecimal"]:
        if not (LON["MIN"] <= num <= LON["MAX"]):
            return False, "Error: el valor ingresado no esta en rango"
    
    return True, ""


#ejercicio 3B 
def analizar_coordenadas(dataset_actual):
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


def posee_lat_lon(latitud, longitud):
    """
    Valida si un registro posee coordenadas válidas.
    Retorna true si tiene latitud y longitud, caso contrario retorna false, 
    ademas retornara un string indicando si posee las coordenadas o no
    para asi agregarlo al diccionario que pide la funcion 3B
    """
    if latitud != "" and longitud == "":
        return False, " Registro Latitud sin longitud"
    elif longitud != "" and latitud == "":
        return False, "Registro con Longitud sin latitud"
    elif latitud == "" and longitud == "":
        return False, "El registro no  posee ni Latitud ni Longitud"
    else:
        return True, "Coordenadas completas"
        
# Ejercicio C

def validar_fecha(valor_celda, formato_fecha):
    """
    Valida si un valor de fecha es correcto según el formato especificado.
    Retorna una tupla (es_valida, motivo) donde es_valida es un booleano que indica si la fecha es válida o no,
    y motivo es un string que explica la razón en caso de que la fecha no sea válida.
    """
    año_actual = datetime.now().year

    if not valor_celda:
        return False, "Fecha vacía"
    
    try:
        fecha_obj=datetime.strptime(valor_celda, formato_fecha) # Intento convertir el valor a un objeto datetime usando el formato especificado
        
        if fecha_obj.year > año_actual:
            return False, "Fecha posterior al año actual"
        else:
            return True, "Fecha válida"
    
    except ValueError:
        return False, "Formato de fecha inválido o fecha inexistente"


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

#Ejercicio 3D
def detectar_registros_con_id_repetidos(dataset_actual):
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
            

#Ejercicio 3-E
def country_codes_invalidos (dataset_actual):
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

#F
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
def validar_incertidumbre_metros(valor):
    """
    Valida si el valor del registro esta en rango y si es numerico
    Valido: retorna True y un str vacio.
    Invalido: retorna False y la causa.
    """
    try:
        valor_numerico = float(valor)
        if not (0 <= valor_numerico <= 100):
            return False, "Error: el valor ingresado no esta en rango"
    except (ValueError, TypeError):
        return False, "Error: el valor ingresado no es de tipo numerico."
    
    return True, ""


# Ejercicio 3G
def generar_resumen_calidad(dataset_actual):
    COLUMNAS_TAXONOMICAS = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]
    resumen = {}
    resumen["total_registros"] = return_total_records(dataset_actual) #Función del ej2 
    
    # Desmpaquetar valores de detectar_errores_geograficos (contador, lista de registros incorrectos)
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




# Ejercicio 3.I

def validad_latitud(valor_latitud):
    """
    Valida si un valor de latitud es correcto.
    Retorna una tupla (es_valida, motivo) donde es_valida es un booleano que indica si la latitud es válida o no,
    y motivo es un string que explica la razón en caso de que la latitud no sea válida.
    """
    if valor_latitud == "":
        return False, "Falta el dato de latitud"
    
    try:
        latitud = float(valor_latitud)
        if not (-90 <= latitud <= 90):
            return False, f"Coordenadas inválidas: {valor_latitud}"
        elif not (LAT_MIN <= latitud <= LAT_MAX):
            return False, f"Fuera de América del sur: {valor_latitud}"
        else:
            return True, "Latitud válida"
    
    except (ValueError, TypeError):
        return False, f"Formato no numérico: {valor_latitud}"

def validad_longitud(valor_longitud):
    """
    Valida si un valor de longitud es correcto.
    Retorna una tupla (es_valida, motivo) donde es_valida es un booleano que indica si la longitud es válida o no,
    y motivo es un string que explica la razón en caso de que la longitud no sea válida.
    """
    if valor_longitud == "":
        return False, "Dato longitud no existe."
    
    try:
        longitud = float(valor_longitud)
        if not (-180 <= longitud <= 180):
            return False, f"Coordenadas inválidas: {valor_longitud}"
        elif not (LON_MIN <= longitud <= LON_MAX):
            return False, f"Fuera de América del sur: {valor_longitud}"
        else:
            return True, "Longitud válida"
    
    except (ValueError, TypeError):
        return False, f"Formato no válido: {valor_longitud}"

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
