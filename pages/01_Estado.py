import streamlit as st
import csv
from pathlib import Path
from src.utilidades import configurar_sidebar, indicador_sidebar

configurar_sidebar()

indicador_sidebar()

#Esta es la pagina de Estado
st.header('Estado del Sistema')
st.subheader("")
logs_path = Path() /"logs"/"operations.log"
#uso un expander para que no estén siempre visibles los logs
with st.expander("Ver Logs", expanded=True):
    #abro el archivo de logs
    with open(logs_path, "r", encoding=("UTF-8")) as f:
     csv_reader = csv.reader(f, delimiter=("|"))
     #guardo todo en una variable data
     data = [[cell.strip() for cell in row] for row in csv_reader]
     #defino los encabezados
    headers = ["Fecha y Hora", "Dataset", "Acción", "Registros", "Estado"]
    #inserto los encabezados en la posición inicial (índice 0)
    data.insert(0, headers)
    #muestro los logs en una tabla
    st.table(data)