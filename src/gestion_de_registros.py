import csv
import  streamlit as st
from pathlib import Path
from src.validaciones_individuales import validacion_de_cambios, validar_registro
from src.utilidades import registrar_en_log, getColumnas, generar_registro_vacio, existen_las_columnas
import operator

# MODIFICACION DE DATOS

# Ejercicio 5.B
#Esta funcion recibe todo lo necesario para poder actualizar un campo de un registro del dataset actual
#y claramente lo actualiza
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

# ELIMINACION DE DATOS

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

# INSERCION DE DATOS

# Ejercicio 4.F y 4.G
def insertar_registro(dataset_actual):
    """ 
    Pide los datos al usuario mediante consola y delega 
    la inserción a la función de insertar_varios_registros.
    """
        
    columnas = getColumnas(dataset_actual) #del ejer2 me devuelve la lista de las columnas del dataset actual 
    registro = generar_registro_vacio(columnas) 
    
    print(f'Insercion manual para {dataset_actual["nombre"]}')
    # se pide al usuario que ingrese los datos para cada columna del registro vacío
    
    for columna in registro: 
        valor = input(f"Ingrese el valor para '{columna}' (Enter para omitir): ")
        registro[columna] = valor
        
    # Acá se delega a insertar varios
    insertar_varios_registros(dataset_actual, [registro])
    
def insertar_varios_registros(dataset_actual, lista_registros):
    """
    Valida, loguea y escribe una lista de registros en el dataset.
    """
    registros_validos = []
    
    # Se valida uno por uno
    for reg in lista_registros:
        if validar_registro(reg, dataset_actual):
            registros_validos.append(reg)
        else:
            print(f"Registro inválido. No se insertará.")
            registrar_en_log(dataset_actual, "INSERT", 1, error=1)
        
    if not registros_validos:
        return
    
    try:
        with open(dataset_actual["PATH"], "r",encoding=dataset_actual["encoding"]) as entrada:
            reader = csv.reader(entrada, delimiter=dataset_actual["separador"])
            contenido = list(reader) #leo todo el contenido del dataset original y lo guardo en una variable
            
        with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"]) as salida:
            writer = csv.writer(salida, delimiter=dataset_actual["separador"])
            writer.writerows(contenido) #escribo todo el contenido del dataset original en el nuevo dataset
             
            for reg in registros_validos: #por cada registro valido que quiero insertar
                writer.writerow(list(reg.values())) #escribo el registro en el nuevo dataset
                 
            registrar_en_log(dataset_actual, "INSERT", len(registros_validos)) #registro en el log la cantidad de registros insertados
            
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo {dataset_actual["PATH"]}")
        registrar_en_log(dataset_actual, "INSERT", 0, error=1)
    except Exception as e:
        print(f"Error: {e}")
        registrar_en_log(dataset_actual, "INSERT", 0, error=1) 


# BUSQUEDA DE DATOS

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

def insertar_registro_streamlit(dataset_actual, nuevo_registro):
    """ Inserta un registro ya armado (desde Streamlit) en el dataset procesado. """
    
    # Validar el registro con la funcion del 4C
    if not validar_registro(nuevo_registro, dataset_actual):
        st.error("El registro ingresado no es válido. No se insertará en el dataset.")
        return
    
    try:
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as entrada:
            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"]) as salida:
                
                reader = csv.reader(entrada, delimiter=dataset_actual["separador"])
                writer = csv.writer(salida, delimiter=dataset_actual["separador"])
                
                # Copiar todas las filas existentes
                for fila in reader:
                    writer.writerow(fila)
                
                # Agregar el nuevo registro al final
                writer.writerow(list(nuevo_registro.values()))
                registrar_en_log(dataset_actual, "INSERT", 1)
                
        st.success("Registro insertado correctamente.")
    except FileNotFoundError:
        st.error(f"No se encontró el archivo {dataset_actual['PATH']}")
  
    except Exception as e:
        st.error(f"Error: {e}")
