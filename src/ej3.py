import csv
from datetime import datetime
from src.ej2 import return_index_position 
from src.ej2 import return_total_records
from constantes import CODIGOS_PAISES, LAT_MIN, LAT_MAX, LON_MIN, LON_MAX


#A
def vereficar_latitude_longitude(dataset_actual):
    contador = 0                                                                                                                    #Contador de registros invalidos = 0
    lista = []                                                                                                                      #Lista de registros incorrectos = vacio

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])

        header = next(csv_reader)
        pos_latitud = header.index("decimalLatitude") if "decimalLatitude" in header else header.index("latitudeDecimal")           #Me guardo la posicion de las columas.
        pos_longitud = header.index("decimalLongitude") if "decimalLongitude" in header else header.index("longitudeDecimal")       #Segun las 2 opciones de nombres

        for fila in csv_reader:
            try:
                latitud = float(fila[pos_latitud])                                                                                 #Convierto la Latitud y Longitud a Float
                longitud = float(fila[pos_longitud])
            except (ValueError, TypeError):                                                                                         
                contador += 1 
                lista.append(fila)                                                                                                  #Incremento el contador si uno de los valores no se pudo convertir 
            else:                                                                                                                                   
                if not(-90 <= latitud <= 90) or not(-180 <= longitud <= 180):                                                       #Agrego al fila del que esta fuera de rango                 
                    contador += 1
                    lista.append(fila)

    return contador, lista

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

def validar_fecha(dataset_actual):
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

        # Recorro
        for num_fila, fila in enumerate(csv_reader, 2):
            for i in indices_de_atributos_fechas:
                nombre_columna=header[i]
                valor_celda = fila[i].strip()
                
                error = False
                motivo = ""
                
                # Validamos
                if not valor_celda:
                    error = True
                    motivo = "Celda vacía"
                else:
                    try:
                        # Usamos el formato de fecha válida que agregamos al diccionario
                        fecha_obj = datetime.strptime(valor_celda, dataset_actual["formato_fecha"])
                        if fecha_obj.year > año_actual:
                            error = True
                            motivo = "Fecha futura"
                    # Uso manejo de errores
                    except ValueError:
                        error = True
                        motivo = "Formato inválido o fecha inexistente"
                # Guardamos si hubo error
                if error:
                    if nombre_columna not in fechas_inv_por_columna:
                        fechas_inv_por_columna[nombre_columna] = [] 
                    fechas_inv_por_columna[nombre_columna].append(f"{valor_celda}({motivo})")
                    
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
def incertidumbre_coordenadas_invalidas(dataset_actual):
    lista = []                                                                                                                      #Lista de registros invalidos = vacia

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.reader(dataset, delimiter=dataset_actual["separador"])

        header = next(csv_reader)

        if "coordinateUncertaintyInMeters" in header:                                                                               #Se comprueba que el campo exista
            pos_campo = header.index("coordinateUncertaintyInMeters")

            for fila in csv_reader:
                try:
                    value = float(fila[pos_campo])
                except (ValueError, TypeError):                                                                                     #Se agrega a la lista si no se puede convertir
                    lista.append(fila)
                else:
                    if not (0 <= value <= 100):                                                                                     #Se agrega a la lista si esta fuera de rango
                        lista.append(fila)
        
    return lista

# Ejercicio 3G
def generar_resumen_calidad(dataset_actual):
    COLUMNAS_TAXONOMICAS = ["kingdom", "phylum", "class", "order", "family", "genus", "species"]
    resumen = {}
    resumen["total_registros"] = return_total_records(dataset_actual) #Función del ej2 
    
    # Desmpaquetar valores de verificar_latitude_longitude
    contador, lista  = vereficar_latitude_longitude(dataset_actual) 
    resumen["coordenadas_invalidas"] = contador
    
    # Fechas inválidas
    fechas = validar_fecha(dataset_actual) 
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


#ejercicio 3H 
def validar_coordenadas(dataset_actual):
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
    

    def coordenadas_en_rango(lat, lon):
        """Valida si las coordenadas estan dentro de los limites
           si lo estan retornara true, sino false,
           ademas devuelve un texto indicando el estado, el cual lo usare en la funcion
           3H para cargarlo en el diccionario"""

        if not (LAT_MIN <= lat <= LAT_MAX):
            return False, "Latitud fuera de rango"
        elif not (LON_MIN <= lon <= LON_MAX):
            return False, "Longitud fuera de rango"
        else:
            return True, "Latitud y Longitud entre los rangos adecuados"

# Ejercicio 3.I(Latitud)

def agrupar_validaciones_latitud(dataset_actual):
    """
    Agrupa todas las lógicas de validación para latitud(Punto A, B y H)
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

            # Lógica del Punto B
            if valor_latitud == "":
                errores_latitud[id_registro] = "Falta el dato de latitud"
                continue 

            # Lógica del Punto A
            try:
                latitud = float(valor_latitud)
                if not (-90 <= latitud <= 90):
                    errores_latitud[id_registro] = f"Coordenadas inválidas: {valor_latitud}"              
               
                # Lógica del Punto H
                elif not (LAT_MIN <= latitud <= LAT_MAX):
                    errores_latitud[id_registro] = f"Fuera de América del sur: {valor_latitud}"
                    
            except (ValueError, TypeError):
                errores_latitud[id_registro] = f"Formato no numérico: {valor_latitud}"

    return errores_latitud

# Ejercicio 3-I (Longitud)
def agrupar_validaciones_longitud(dataset_actual):
    """
    Agrupa todas las lógicas de validación para longitud (Punto A, B y H).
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

            # Lógica del Punto B
            if valor_longitud == "":
                errores_longitud[id_registro] = "Dato longitud no existe."
                continue

            # Lógica del Punto A
            try:
                longitud = float(valor_longitud)
                if not (-180 <= longitud <= 180):
                    errores_longitud[id_registro] = f"Coordenadas inválidas: {valor_longitud}"
                
                # Lógica del Punto H
                elif not (LON_MIN <= longitud <= LON_MAX):
                    errores_longitud[id_registro] = f"Fuera de América del sur: {valor_longitud}"
                    
            except (ValueError, TypeError):
                errores_longitud[id_registro] = f"Formato no válido: {valor_longitud}"

    return errores_longitud
