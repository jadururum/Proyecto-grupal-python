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
