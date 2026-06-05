import csv

from src.validaciones_individuales import validacion_de_cambios

from src.utilidades.logs import registrar_en_log


def actualizar_un_campo (dataset_actual, id_a_buscar, valor_id, columna_a_buscar, valor_nuevo):
    """
    Esta función actualiza un campo de un mismo registro, recibe el dataset a modificar, el id del registro a modificar,
      el nombre de la columna a modificar, y el nuevo valor para esa columna.
    """
    try:
      #abro el dataset como lectura, y el nuevo como escritura
      with open(dataset_actual["PATH"], "r",encoding=dataset_actual["encoding"]) as entrada:
        with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"]) as salida:
            reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
            writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
            # por cada fila leo y veo si es el registro que necesito
            writer.writeheader()
            for fila in reader:
                if fila[id_a_buscar] == (valor_id):
                    #Se actualiza si el campos es valido y registra la actulizacion
                    es_valido, msj = validacion_de_cambios(dataset_actual, fila, {columna_a_buscar : valor_nuevo})
                    if es_valido:
                        fila.update({columna_a_buscar : valor_nuevo})
                        registrar_en_log(dataset_actual, "UPDATE", 1)
                    else:
                        registrar_en_log(dataset_actual, "UPDATE", 1, 1)
                    print(msj)  #Imprime si se pudo hacer la actualizacion o no.

                #de cualquier modo escribo en el archivo nuevo
                writer.writerow(fila)
    except FileNotFoundError:
       print(f"No se encontro el archivo {dataset_actual["PATH"]}")
       registrar_en_log(dataset_actual, "UPDATE", 1, 1)
    except Exception as e:
     print(f"Error: {e}")
     registrar_en_log(dataset_actual, "UPDATE", 1, 1)


#Ejercicio 5C
#IDEM 5B, pero actualiza varios campos del mismo registro en vez de solo uno
#Los recibe como un diccionario, por eso trabaja con el dataset como diccionario
def actualizar_multiples_campos(dataset_actual, id_a_buscar, valor_id, campos_a_actualizar):
    """
    Esta función actualiza varios campos de un mismo registro, recibe el dataset a modificar, el id del registro a modificar, 
    y un diccionario con los campos a actualizar y sus nuevos valores.
    """
    try:
        #abro ambos archivos, el dataset original y el que voy a terminar procesando
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as entrada:
            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as salida:

                reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
                writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])
                #escribo el header
                writer.writeheader()
                #recorro las filas del dataset original, si encuentro el id que busco
                for fila in reader:
                    if fila[id_a_buscar] == valor_id:
                        #Se actualiza si todos sus campos son validos y registra la actulizacion
                        es_valido, msj = validacion_de_cambios(dataset_actual, fila, campos_a_actualizar)
                        if es_valido:
                            fila.update(campos_a_actualizar)
                            registrar_en_log(dataset_actual, "UPDATE", len(list(campos_a_actualizar.keys())))
                            se_acutlizo = True
                            mensaje = "El registro se actualizó correctamente." 
                        else:
                            registrar_en_log(dataset_actual, "UPDATE", 1, 1)
                            mensaje = f"Error. {msj}"
                        print(msj)  #Imprime si se pudo hacer la actualizacion o no.

                    #y de cualquier manera escribo esa fila en el archivo nuevo
                    writer.writerow(fila)
        return se_acutlizo, mensaje
    except FileNotFoundError:
        print(f"Error: El archivo {dataset_actual["PATH"]} no existe")
        registrar_en_log(dataset_actual, "UPDATE", 1, 1)

    except Exception as e:
        print(f"Error: {e}")
        registrar_en_log(dataset_actual, "UPDATE", 1, 1)
