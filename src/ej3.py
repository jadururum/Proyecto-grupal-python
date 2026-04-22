import csv

#ejercicio 3B 
def analizar_coordenadas(dataset_actual):
    registros = {} #diccionario donde almacenare el numero de registro y la coordenada que falta en el mismo

    with open(dataset_actual["PATH"], "r", encoding=(dataset_actual["encoding"])) as dataset:
        csv_reader = csv.reader(dataset, delimiter=(dataset_actual["separador"]))

        header = next(csv_reader)

        #me guardo las posiciones de las columnas que quiero analizar
        pos_latitud = header.index("decimalLatitude")
        pos_longitud = header.index("decimalLongitude")

        #contador de  cantidad de registros/filas
        cant = 1

        #recorro cada registro
        for fila in csv_reader :
            latitud = fila[pos_latitud].strip()     #tomo lo que hay en las columnas que quiero analizar
            longitud = fila[pos_longitud].strip()   #“uso .strip() para asegurarme de que los valores vacíos con espacios también se detecten como nulos

            #veo si ese registro posee alguna de las condiciones 
            if latitud != "" and longitud == "":
                registros[cant] = "Latitud sin longitud"      #si cumple con alguna de las condiciones lo agrego al diccionario
            elif longitud != "" and latitud == "":
                registros[cant] = "Longitud sin latitud"
            
            cant += 1

    return registros
        
