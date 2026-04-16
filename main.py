import csv
from pathlib import Path

#esto es una constante con la informacion de cada dataset
#esto se deberia guardar en un archivo aparte eventualmente, junto con otras constantes y tal
DATASETS_INFO = {
    1 : {
        "nombre" : "xenocanto",
        "PATH" : Path('raw_datasets') /"xenocanto"/"Occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 13471,
    },
    2 : {
        "nombre" : "iNaturalist",
        "PATH" : Path('raw_datasets') /"inaturalist"/"observations.csv",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 1229610,
    },
    3 : {
        "nombre" : "IADIZA",
        "PATH" : Path('raw_datasets') /"iadiza"/"occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : "\t",
        "cant" : 2365,
    },
}

id = int(input(f"Ingrese el dataset que quiere abrir \n 1. Xeno-Canto \n 2. iNaturalist \n 3. IADIZA"))

#aca guardo los datos del dataset seleccionado en una variable para acceder mas facil
dataset_actual = DATASETS_INFO[id]
#y abro el dataset con csv.reader con los datos que tengo, la codificacion y eso
dataset = open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"]))
csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

#imprimo las 10 primeras filas del dataset seleccionado, como prueba
for i in range(10):
    header = next(csv_reader)
    print(header)
dataset.close()