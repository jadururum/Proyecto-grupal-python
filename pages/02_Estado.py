import streamlit as st
import csv
import pandas as pd
import datetime as dt
from src.utilidades import configurar_sidebar, indicador_sidebar, mostrar_sidebar,cargar_dataset
from constantes import DATASETS_INFO, PATH_LOG


mostrar_sidebar()
configurar_sidebar()

clave=st.session_state.get("dataset_elegido")
df=cargar_dataset(clave)

indicador_sidebar(df)

#Esta es la pagina de Estado
st.header('Estado del Sistema')

logs_path = PATH_LOG

key_actual = st.session_state.get("dataset_elegido")
nombre_actual = DATASETS_INFO[key_actual]["nombre"]



with st.expander("Ver Logs", expanded=True): #uso un expander para que no estén siempre visibles los logs
    
    #   4E
    if logs_path.exists():
        df_logs = pd.read_csv(
            logs_path, 
            sep="\s*\|\s*",  # acepta espacios alrededor del |
            names=["Fecha y Hora", "Dataset", "Acción", "Registros", "Estado"], 
            encoding="utf-8",
            engine="python"  # necesario para usar regex en sep
        )

        df_logs = df_logs.apply(
            lambda x: x.str.strip() if x.dtype == "object" else x
        )
    
        
        df_logs["Fecha y Hora"] = pd.to_datetime(
            df_logs["Fecha y Hora"], 
            errors="coerce"
        )
        
        df_logs = df_logs[df_logs["Dataset"] == nombre_actual]
        df_filtrado = df_logs.copy()
    
        operaciones = ["Todas", "INSERT", "UPDATE", "DELETE", "ERROR"]
        filtro_operacion = st.selectbox(
            "Filtrar por operacion: ",
            options=operaciones
        )
    
        fechas = st.date_input(
            "Rango de fechas: ", 
            value=[], 
            key="fechas"
        )
        
        if len(fechas) == 2:
            fecha_desde, fecha_hasta = fechas
            df_filtrado = df_filtrado[
                (df_filtrado["Fecha y Hora"].dt.date >= fecha_desde) &
                (df_filtrado["Fecha y Hora"].dt.date <= fecha_hasta)
            ]
            
        if filtro_operacion == "ERROR":
            df_filtrado = df_filtrado[
                df_filtrado["Estado"] == "ERROR"
            ]
        elif filtro_operacion != "Todas":
            df_filtrado = df_filtrado[
                df_filtrado["Acción"] == filtro_operacion
            ]
            
    
        st.dataframe(df_filtrado)
        
        col1, col2, col3, col4 = st.columns(4)
        
        errores = (df_logs["Estado"] == "ERROR").sum()
        inserciones = len(df_logs[df_logs["Acción"] == "INSERT"])
        actualizaciones = len(df_logs[df_logs["Acción"] == "UPDATE"])
        eliminaciones = len(df_logs[df_logs["Acción"] == "DELETE"])
        
        col1.metric("Errores", errores)
        col2.metric("Inserciones", inserciones)
        col3.metric("Actualizaciones", actualizaciones)
        col4.metric("Eliminaciones", eliminaciones)
    else:
        st.info('No hay operaciones registradas')