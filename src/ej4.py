import csv
from datetime import datetime
from src.ej2 import getColumnas
from src.ej3 import posee_lat_lon, validar_fecha, validar_latitud, validar_longitud
from constantes import CODIGOS_PAISES, LAT_MIN, LAT_MAX, LON_MIN, LON_MAX, DATASETS_INFO
import src.ej7 as log
#diccionario del ejercicio A(provisional)
Datasets = {
    "xenocanto": {
        "catalogNumber" : "XC999540",
        "basisOfRecord" : "HumanObservation / MachineObservation",
        "collectionCode": "Wildlife sounds - Birds",
        "genus": "Elaenia / Vanellus"
    },
    "inaturalist": {
        "modified": "2020-10-27T19:46:33Z",
        "collectionCode": "Observations",
        "catalogNumber": "42369866",
        "identifiedBy": "Lucas Rubio",
        "captive": "wild"
    },
    "iadiza": {
        "collectionCode": "COI",
        "basisOfRecord" : "PRESERVED_SPECIMEN",
        "recordedBy" : "R.G. Spurr / Miguel I. Christie",
        "occurrenceStatus" : "PRESENT",
        "continent" : "SOUTH_AMERICA"
    }
}


# Ejercicio B

def generar_registro_vacio(columnas):
    """
    Recibe la lista de columnas del dataset y
    genera un registro vacío con valores
    inicializados. 
    """
    registro = {c: "" for c in columnas if c.lower() not in ('id', 'occurrenceid')}
    
    return registro


# Ejercicio C

def validar_country_code_registro(country_code):
    """
    Valida que el código de país exista y esté en la lista
    de constantes válidas.
    Retorna un boolean.
    """
    codigo= country_code.strip()
    if not codigo:
        return False
    if codigo not in CODIGOS_PAISES:
        return False
    return True

def validar_incertidumbre_registro(incertidumbre):
    """
    Valida que la incertidumbre recibida sea numérica y
    esté entre 0 y 100.
    Retorna un boolean.
    """
    s_incertidumbre=incertidumbre.strip()

    if not s_incertidumbre:
        return False
    try:
        f_incertidumbre=float(s_incertidumbre)
        if not (0 <= f_incertidumbre <= 100):
            return False
        return True
    except (ValueError, TypeError):
        return False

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

    lat_valida,_=validar_latitud(lat)
    lon_valida,_=validar_longitud(lon)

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
        codigo_valido=validar_country_code_registro(codigo)
        if not codigo_valido:
            return False
    
    incertidumbre=registro.get("coordinateUncertaintyInMeters")
    if incertidumbre is not None:
        incertidumbre_valido=validar_incertidumbre_registro(incertidumbre)
        if not incertidumbre_valido:
            return False
    
    return True

#ejercicio D
def preparar_registro(estructura_A, nombre_dataset, ultimo_id):
    # Acceder al subdiccionario del dataset elegido
    registro_dict = estructura_A[nombre_dataset]

    nuevo_id = ultimo_id + 1

    # Copiar y agregar ID
    registro_completo = registro_dict.copy()
    registro_completo["ID"] = nuevo_id

    # obtengo las columnas de los datos de la estructura A, y las cargo junto a sus datos en una lista para agregar al csv
    fila_csv = [] #lista donde cargare los datos a agregar en el dataset
    columnas = list(registro_completo.keys())
    for col in columnas:
        fila_csv.append(registro_completo[col])

    return fila_csv

def insertar_registro(dataset_actual):
    """ Pide un registro al usuario, lo valida y lo inserta en el dataset /processed_datasets. """
    
    
    columnas = getColumnas(dataset_actual) #del ejer2 me devuelve la lista de las columnas del dataset actual 
    registro = generar_registro_vacio(columnas) 
    
    # se pide al usuario que ingrese los datos para cada columna del registro vacío
    
    for columna in registro: 
        valor = input(f"Ingrese el valor para '{columna}' (Enter para omitir): ")
        registro[columna] = valor
    # 4 validar el registro usando la función del ejercicio C
    
    if not validar_registro(registro, dataset_actual):
        print("El registro ingresado no es válido. No se insertará en el dataset.")
        return
    
    # si el registro es válido, agregarlo al dataset usando la función del ejercicio D
    try:
     with open(dataset_actual["PATH"], "r",encoding=dataset_actual["encoding"]) as entrada:
         with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"]) as salida:
             
             reader = csv.reader(entrada, delimiter=dataset_actual["separador"])
             writer = csv.writer(salida, delimiter=dataset_actual["separador"])
             
             # por cada fila leo 
             for fila in reader:
                 writer.writerow(fila) #escribo la fila leida en el nuevo csv
                 
             # termino de escribir y escribo el nuevo registro al final
             writer.writerow(list(registro.values()))
             log.registrar_en_log(dataset_actual, "INSERT", 1)
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo {dataset_actual["PATH"]}")
        log.registrar_en_log(dataset_actual, "INSERT", 1, 1)
    except Exception as e:
        print(f"Error: {e}")
        log.registrar_en_log(dataset_actual, "INSERT", 1, 1)