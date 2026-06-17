from constantes import CODIGOS_PAISES, LAT, LON, LAT_MIN, LAT_MAX, LON_MIN, LON_MAX
from datetime import datetime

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


def coordenadas_en_rango(lat, lon):
    """Valida si las coordenadas estan dentro de los limites
        si lo estan retornara  un texto indicando el estado, el cual lo usare en la funcion
        3H para cargarlo en el diccionario"""

    try:
        lat_num = float(lat)
        lon_num = float(lon)
        if not (LAT_MIN <= lat_num <= LAT_MAX):
            return  True, "Latitud fuera de rango"
        elif not (LON_MIN <= lon_num <= LON_MAX):
            return True, "Longitud fuera de rango"
        else:
            return True, "Latitud y Longitud entre los rangos adecuados"
    except (ValueError, TypeError):
        return False, "Error: el valor ingresado no es de tipo numerico."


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
    

def validar_country_code_registro(country_code):
    """
    Valida que el código de país exista y esté en la lista
    de constantes válidas.
    Retorna un boolean.
    """
    codigo= country_code.strip()
    if not codigo:
        return False, "Error. valor invalido"
    if codigo not in CODIGOS_PAISES:
        return False, "Error. este codigo no existe."
    return True, ""

# Función principal

def validar_registro(registro,dataset_actual):
    """
    Función que implementa todas las funciones de
    validación para un registro.
    Retorna un boolean.
    """
    # Primero valido que tenga latitud y longitud, y que sean válidas
    lat=registro.get("decimalLatitude","") or registro.get("latitudeDecimal","")
    lon=registro.get("decimalLongitude","") or registro.get("longitudeDecimal","")

    lat_valida,_= validad_latitud(lat)
    lon_valida,_= validad_longitud(lon)

    if not lat_valida or not lon_valida:
        return False
    
    # Luego valido la fecha, si el dataset tiene la columna de fecha
    fecha = registro.get("eventDate") or registro.get("modified") or registro.get("dateIdentified")
    formato_fecha = dataset_actual.get("formato_fecha")

    es_fecha_valida,_ = validar_fecha(fecha, formato_fecha)
    if not es_fecha_valida:
        return False
    
    # Por si tiene countryCode o coordinateUncertaintyInMeters:

    codigo=registro.get("countryCode")
    if codigo is not None:
        codigo_valido, txt=validar_country_code_registro(codigo)
        if not codigo_valido:
            return False
    
    valor_incertidumbre=registro.get("coordinateUncertaintyInMeters")
    if valor_incertidumbre is not None:
        incertidumbre = validar_incertidumbre_metros(valor_incertidumbre)
        if not incertidumbre:
            return False

    return True

# Ejercicio 5.D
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
        elif columna in dataset_actual["atributos_fechas"]:  #C
            es_valido, error = validar_fecha(nuevo_valor, dataset_actual["formato_fecha"])        
        elif columna == "coordinateUncertaintyInMeters":  #F
            es_valido, error = validar_incertidumbre_metros(nuevo_valor)
        elif columna == "countryCode":
            es_valido, error = validar_country_code_registro(nuevo_valor)
        else:
            continue

        if not es_valido: 
            return False, error

    #Buscar latitud y longitud
    lat = next((x for x in list(nueva_fila.keys()) if x in ["decimalLatitude", "latitudeDecimal"]), None)
    lon = next((x for x in list(nueva_fila.keys()) if x in ["decimalLongitude", "longitudeDecimal"]), None )

    #Validacion de consistencias
    if lat is not None and lon is not None:
        valido, error = posee_lat_lon(nueva_fila[lat], nueva_fila[lon])  #B
        if not valido: return False, error

        valido, error = coordenadas_en_rango(nueva_fila[lat], nueva_fila[lon])  #H
        if not valido: return False, error

    return True, "Los cambios son validos."
