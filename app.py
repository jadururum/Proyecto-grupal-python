import streamlit as st
 

import streamlit as st

pages = [
    st.Page("pages/00_Iniciar.py", title= "Inicio"),
    st.Page("pages/01_Estado.py", title="Estado"),
    st.Page("pages/02_Busqueda.py", title="Búsqueda"),
    st.Page("pages/03_Visualizacion.py", title="Visualización"),
    st.Page("pages/05_Gestion_de_registros.py", title="Gestión de registros"),
    st.Page("pages/06_Datasets.py", title="Datasets"), 
    st.Page("pages/07_Ficha_de_datos.py", title= "Ficha de datos")
    ]

pg = st.navigation(pages)
pg.run()