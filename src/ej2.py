# Ejercicio 2.C
def return_index_position(header: list):
    """
    Recibe la lista del header(encabezado) de un dataset
    y devuelve un diccionario con el índice de
    las columnas.
    """
    indices = {} #Dictionary to save the results

    for indice, columna in enumerate(header):
        indices[columna] = indice

    return indices