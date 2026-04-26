import csv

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
    registro = {c: None for c in columnas if c.lower() not in ('id', 'occurrenceid')}
    
    return registro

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

