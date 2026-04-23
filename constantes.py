from pathlib import Path


# Constantes

DATASETS_INFO = {
    1 : {
        "nombre" : "xenocanto",
        "PATH" : Path('..') / "raw_datasets" / "xenocanto" / "Occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 13471,
    },
    2 : {
        "nombre" : "iNaturalist",
        "PATH" : Path('..')/"raw_datasets" /"inaturalist"/"observations.csv",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 1229610,
    },
    3 : {
        "nombre" : "IADIZA",
        "PATH" : Path('..')/"raw_datasets" /"iadiza"/"occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : "\t",
        "cant" : 2365,
    },
}
