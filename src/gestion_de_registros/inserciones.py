import csv
import streamlit as st

from src.validaciones_individuales import validar_registro

from src.utilidades.logs import registrar_en_log

from src.utilidades.datasets import getColumnas

from src.utilidades.registros import generar_registro_vacio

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
