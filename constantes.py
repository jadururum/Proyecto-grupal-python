from pathlib import Path


# Constantes

DATASETS_INFO = {
    1 : {
        "nombre" : "xenocanto",
        "PATH" : Path('..') / "raw_datasets" / "xenocanto" / "Occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 13471,
        "atributos_fechas": ["eventDate", "verbatimEventDate"],
        "formato_fecha":"%Y-%m-%d"
    },
    2 : {
        "nombre" : "iNaturalist",
        "PATH" : Path('..')/"raw_datasets" /"inaturalist"/"observations.csv",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 1229610,
        "atributos_fechas": ["eventDate","dateIdentified","modified"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z"
    },
    3 : {
        "nombre" : "IADIZA",
        "PATH" : Path('..')/"raw_datasets" /"iadiza"/"occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : "\t",
        "cant" : 2365,
        "atributos_fechas": ["eventDate","dateIdentified","modified","georeferencedDate"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z"
    },
}
