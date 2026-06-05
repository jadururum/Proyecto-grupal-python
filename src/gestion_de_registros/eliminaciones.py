import csv
import operator
from pathlib import Path
from src.validaciones_individuales import validacion_de_cambios
from src.utilidades.logs import registrar_en_log

# Ejercicio 6.A
def eliminar_registro_por_id(dataset_actual, id):
    """
    Crea el dataset en la carpeta 'processed_datasets' en caso de no existir,
    y borra el registro con el ID ingresado.
    """
    encontrado = False
    try:
        # Abro el archivo original para lectura y luego el nuevo para escritura
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
            reader = csv.DictReader(original, delimiter=dataset_actual["separador"])

            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as nuevo:
                writer = csv.DictWriter(nuevo, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
                # Escribo el encabezado en el nuevo dataset
                writer.writeheader()
                #Detecto el nombre de la columna con ID
                columna_id = "id" if "id" in reader.fieldnames else "gbifID"
                # Recorro las filas
                for fila in reader:
                    if fila[columna_id] == str(id):
                        encontrado = True
                        continue  # Si encuentro el id, no escribo el registro
                    writer.writerow(fila)
        
        if encontrado:
            print(f"Registro con id {id} eliminado.")
            registrar_en_log(dataset_actual, "DELETE", 1)  # se eliminó 1 registro
        else:
            print(f"No se encontró el id {id} en el dataset.")
            registrar_en_log(dataset_actual, "DELETE", 0, error=1)  # error: no se encontró

    except FileNotFoundError:
        print("El archivo original no fue encontrado.")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)
    
    return encontrado

# Ejercicio 6.B
def eliminar_registros_por_valores(dataset_actual, columna_objetivo, valores_a_eliminar):
    """
    Crea un nuevo dataset en 'processed_datasets' copiando los datos del original,
    pero eliminando los registros cuyo valor en la columna indicada esté en la lista
    de valores a eliminar.
    """
    registros_eliminados = 0
    try:
        # Construyo el nombre del archivo de salida a partir del original
        nombre_nuevo = dataset_actual["PATH"].stem + "_filtrado.csv"
        ubicacion = Path("processed_datasets") / nombre_nuevo

        # Abro el archivo original para lectura
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
            # Dentro de ese bloque, abro el nuevo archivo para escritura
            with open(ubicacion, "w", encoding=dataset_actual["encoding"], newline="") as nuevo:
                reader = csv.DictReader(original, delimiter=dataset_actual["separador"])
                writer = csv.DictWriter(nuevo, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])

                # Escribo el header en el nuevo archivo
                writer.writeheader()

                # Recorro fila por fila
                for fila in reader:
                    if fila[columna_objetivo] not in valores_a_eliminar:
                        writer.writerow(fila)
                    else:
                        #si no escribo ese registro en el nuevo archivo, sumo 1 a los eliminados
                        registros_eliminados += 1

        #si no ocurrio ningun error, registro en el log la cantidad de archivos eliminados
        registrar_en_log(dataset_actual, "DELETE", registros_eliminados)

    #en caso de error, notifico
    except FileNotFoundError:
        print("El archivo original no fue encontrado.")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)


#Ejercicio 6.C
# Para este ejercicio uso la libreria operator, para que el codigo no quede tan feo
# La otra opcion es usar if y varios elif, pero a mi parecer no queda bien
def eliminar_registros(dataset_actual, columna, condicion, valor):
    """
    Esta función elimina todos los registros basado en una condición, de un dataset.
    Recibe el dataset a analizar, la columna donde buscar el dato a comparar,
    la condición que debe cumplir dicho dato, y el valor con el que lo voy a comparar.
    Guarda el dataset modificado en un nuevo archivo.
    """
    registros_eliminados = 0
    try:
        # Diccionario que mapea el string al operador real
        operadores = {
            "==": operator.eq,
            "!=": operator.ne,
            ">": operator.gt,
            "<": operator.lt,
            ">=": operator.ge,
            "<=": operator.le
        }

        # Obtengo la función correspondiente a la condición que recibí
        operacion = operadores.get(condicion)

        # Si la condición no es válida, salgo
        if operacion is None:
            print("Condición inválida")
            return 

        # Abro los archivos de los dataset
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as entrada:
            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as salida:

                reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
                writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])

                # Escribo el header
                writer.writeheader()

                # Recorro las filas del dataset
                for fila in reader:
                    dato = fila[columna]
                    # Intento convertirlo a número
                    try:
                        dato = float(dato)
                        valor_a_comparar = float(valor)
                    except:
                        valor_a_comparar = valor

                    # Evalúo la condición de forma genérica
                    eliminar = operacion(dato, valor_a_comparar)

                    if not eliminar:
                        writer.writerow(fila)
                    else:
                        registros_eliminados += 1

        #Registro en el log
        registrar_en_log(dataset_actual, "DELETE", registros_eliminados)

    except FileNotFoundError:
        print(f"Error: Archivo {dataset_actual['PATH']} no encontrado")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)
    except Exception as e:
        print(f"Error: {e}")
        registrar_en_log(dataset_actual, "DELETE", 0, error=1)
        
# Ejercicio 6.E y 6.F
def sanitizar_dataset(dataset_actual):
    """
    Esta función elimina los registros duplicados y los registros con datos inválidos de un dataset.
    Recibe el dataset a analizar, y guarda el dataset modificado en un nuevo archivo.
    """
    informe = {"cant eliminados": 0,
               "porcentaje": 0.0,
               "motivos": []}
    ids_procesados = set()

    with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
        with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as nuevo:
            reader = csv.DictReader(original, delimiter=dataset_actual["separador"])
            writer = csv.DictWriter(nuevo, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
            
            writer.writeheader()
            clave_id = reader.fieldnames[0] 

            total_registros = 0
            for fila in reader:
                total_registros += 1
                id_actual = fila[clave_id]

                if id_actual in ids_procesados:
                    informe["cant eliminados"] += 1
                    informe["motivos"].append({"id": id_actual, "eliminado": "ID repetido"})
                    continue
                
                # validacion_decambios esta en ej5.py, D 
                es_valido, msj = validacion_de_cambios(dataset_actual, fila, fila)

                if es_valido:
                    ids_procesados.add(id_actual)
                    writer.writerow(fila)
                else:
                    informe["cant eliminados"] += 1
                    informe["motivos"].append({"id": id_actual, "eliminado": msj})
    
    if total_registros > 0:
        informe["porcentaje"] = (informe["cant eliminados"] * 100) / total_registros

    #Una vez terminado registro en el log las eliminaciones  (ejercicio 7E)
    registrar_en_log(dataset_actual, "DELETE", informe["cant eliminados"])

    return informe
