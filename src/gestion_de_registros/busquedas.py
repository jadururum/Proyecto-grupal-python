import csv

from src.utilidades.datasets import existen_las_columnas

# Ejercicio 5.A
def busqueda_multicriterio(dataset_actual, filtros):
    """
    Busca en el dataset columnas con datos espesificos y los retorna en una lista
    """
    lista = []

    with open(dataset_actual["PATH"], "r",  encoding=dataset_actual["encoding"]) as dataset:
        csv_reader = csv.DictReader(dataset, delimiter=dataset_actual["separador"])

        traductor, errores = existen_las_columnas(list(filtros.keys()), csv_reader.fieldnames)  #Se le pasa una lista con los nombres de los registros ingresados y del dataset

        #Se muestra que columnas (ingresadas por el usuario) no se encontraron y retorna una lista vacia.
        if errores:                                                                                 
            print(f"Error: Las siguientes columnas no existen en el dataset {errores}")             
            return []
        
        for fila in csv_reader:                 
            coincide_todo = True
            for col, val in filtros.items():
                col_buscado = traductor[col]
                #Si un valor no coincide con el buscado, se detiene y sigue con la otra fila
                if fila[col_buscado] != str(val):                                                  
                    coincide_todo = False
                    break
            if coincide_todo:                                                                   
                lista.append(fila)

    return lista

