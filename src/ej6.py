import csv 
from pathlib import Path
import operator

# Ejercicio 6.A

def eliminar_registro_por_id(dataset_actual,id):
    """
    Crea el dataset en la carpeta 'processed_datasets' en caso de no existir,
    y borra el registro con el ID ingresado.
    """
    encontrado= False
    try:
        # Abro el archivo original para lectura y luego el nuevo para escritura
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
            reader = csv.DictReader(original, delimiter=dataset_actual["separador"])

            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline = "") as nuevo:
                writer=csv.DictWriter(nuevo,fieldnames=reader.fieldnames,delimiter=dataset_actual["separador"])
                # Escribo el encabezado en el nuevo dataset
                writer.writeheader()
                # Recorro las filas
                for fila in reader:
                    if fila["id"] == str(id):
                        encontrado = True
                        continue # Si encuentro el id, no escribo el registro
                    writer.writerow(fila)
        
        if encontrado:
            print(f"Registro con id {id} eliminado.")
        else:
            print(f"No se encontró el id {id} en el dataset.")

    except FileNotFoundError:
        print("El archivo original no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
    
    return encontrado

#ejercicio B

def eliminar_registros_por_valores(dataset_actual, columna_objetivo, valores_a_eliminar):
    # creo un nuevo dataset el cual sera almacenado en la carpeta processed_datsets
    #este nuevo dataset copiara los datos del original, pero solo los que cumplan con la condicion

    try : 

         # Construyo el nombre del archivo de salida a partir del original
        nombre_nuevo = dataset_actual["PATH"].stem + "_filtrado.csv"   #creo el nuevo nombre del datset copiado
        ubicacion = Path("processed_datasets") / nombre_nuevo          #guardo la ruta donde sera almacenado el mismo

        # Abro el archivo original para lectura
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as original:
            # Dentro de ese bloque, abro el nuevo archivo para escritura
            with open(ubicacion, "w", encoding=dataset_actual["encoding"], newline="") as nuevo:
            
                reader = csv.DictReader(original, delimiter=dataset_actual["separador"])   #lector 
                writer = csv.DictWriter(nuevo, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"]) #escritor del nuevo con los headers del original
            
                # Escribo el header en el nuevo archivo
                writer.writeheader()
            
                # Recorro fila por fila
                for fila in reader:
                    #elimino los que estan dentro de la lista de valores pasada por el usuario, dentro de la columna indicada
                    if fila[columna_objetivo] not in valores_a_eliminar:     
                        writer.writerow(fila)

    except FileNotFoundError:
        print("El archivo original no fue encontrado.")
    except Exception as e : 
        print(f"Ocurrió un error inesperado: {e}")

#Ejercicio 6C
#para este ejercicio uso la libreria operator, para que el codigo no quede tan feo
#la otra opcion es usar if y varios elif, pero a mi parecer no queda bien
def eliminar_registros(dataset_actual, columna, condicion, valor):
    """
    Esta funcion elimina todos los registros basado en una condicion, de un dataset. Recibe el dataset a analizar, dataset_actual, la columna donde buscar el dato a comparar
    la condicion que debe cumplir dicho dato, y el valor con el que lo voy a comparar. Guarda el dataset modificado en un nuevo archivo
    """
    try:
        #diccionario que mapea el string al operador real
        #usando operator, uso string de operador que recibo y lo asigno a la operacion que voy a usar
        operadores = {
            "==": operator.eq,
            "!=": operator.ne,
            ">": operator.gt,
            "<": operator.lt,
            ">=": operator.ge,
            "<=": operator.le
        }

        #obtengo la función correspondiente a la condición que recibí
        operacion = operadores.get(condicion)

        #si la condición no es válida, salgo
        if operacion is None:
            print("Condición inválida")
            return

        #abro los archivos de los dataset archivos
        with open(dataset_actual["PATH"], "r", encoding=dataset_actual["encoding"]) as entrada:
            with open(dataset_actual["PATH_SALIDA"], "w", encoding=dataset_actual["encoding"], newline="") as salida:

                reader = csv.DictReader(entrada, delimiter=dataset_actual["separador"])
                writer = csv.DictWriter(salida, fieldnames=reader.fieldnames, delimiter=dataset_actual["separador"])

                #escribo el header
                writer.writeheader()

                #recorro las filas del dataset
                for fila in reader:
                    #agarro el dato de la columna que busco
                    dato = fila[columna]
                    #intento convertirlo a número
                    try:
                        dato = float(dato)
                        valor_a_comparar = float(valor)
                    except:
                        valor_a_comparar = valor

                    #evalúo la condición de forma genérica
                    eliminar = operacion(dato, valor_a_comparar)

                    #si no cumple la condición, lo escribo
                    if not eliminar:
                        writer.writerow(fila)
    except FileNotFoundError:
        print(f"Error: Archivo {dataset_actual["PATH"]} no encontrado")
    except Exception as e:
        print(f"Error: {e}")


#Ejercicioo 7.B

def registrar_en_log(dataset_actual, operacion, cantidad):
    # Defino el formato
    fecha = 1234 #Acá tengo que llamar a la función 7.A
    linea = f"{fecha} | {dataset_actual['nombre']} | {operacion} | {cantidad} registros\n"
    
    try:
        with open(Path('..')/"logs"/"operations.log", "a", encoding=dataset_actual["encoding"]) as f:
            f.write(linea)
    except FileNotFoundError:
        print("No se encontró la carpeta 'logs'.")
