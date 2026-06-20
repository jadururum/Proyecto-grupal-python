import streamlit as st

from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset, eliminar_por_valores, eliminar_por_condicion, eliminar_por_id, mostrar_sidebar, registrar_en_log
from src.validaciones_individuales import validar_registro, validacion_de_cambios
from src.gestion_de_registros import insertar_registro_streamlit, actualizar_multiples_campos
from constantes import DATASETS_INFO

# Configuración inicial del sidebar

mostrar_sidebar()
configurar_sidebar()

# Obtengo el dataset elegido
clave_dataset = st.session_state.get("dataset_elegido")
df = cargar_dataset(clave_dataset)

indicador_sidebar(df)

st.header("Gestión de registros")
#4A


if clave_dataset:

    dataset_actual = DATASETS_INFO[clave_dataset]

    # Formulario para ingresar un nuevo registro
    with st.expander("Agregar un nuevo registro"):
        with st.form("form_nuevo_registro"):
            if clave_dataset in [1, 2]:
                # Campos comunes para dataset 1 y 2
                scientific_name = st.text_input("Scientific Name")
                family = st.text_input("Family")
                order = st.text_input("Order")
                country_code = st.text_input("Country Code")
                event_date = st.text_input("Event Date (YYYY-MM-DD)")
                lat = st.text_input("Latitud (decimalLatitude)")
                lon = st.text_input("Longitud (decimalLongitude)")
                incertidumbre = st.text_input("Coordinate Uncertainty (m)")

                nuevo_registro = {
                    "scientificName": scientific_name,
                    "family": family,
                    "order": order,
                    "countryCode": country_code,
                    "eventDate": event_date,
                    "decimalLatitude": lat,
                    "decimalLongitude": lon,
                    "coordinateUncertaintyInMeters": incertidumbre
                }

            elif clave_dataset == 3:
                # Campos adaptados para IADIZA (sin countryCode)
                scientific_name = st.text_input("Scientific Name")
                family = st.text_input("Family")
                order = st.text_input("Order")
                event_date = st.text_input("Event Date (YYYY-MM-DD)")
                lat = st.text_input("Latitud (decimalLatitude)")
                lon = st.text_input("Longitud (decimalLongitude)")
                incertidumbre = st.text_input("Coordinate Uncertainty (m)")

                nuevo_registro = {
                    "scientificName": scientific_name,
                    "family": family,
                    "order": order,
                    "eventDate": event_date,
                    "decimalLatitude": lat,
                    "decimalLongitude": lon,
                    "coordinateUncertaintyInMeters": incertidumbre
                }

            submit = st.form_submit_button("Insertar registro")

        if submit:
            insertar_registro_streamlit(dataset_actual, nuevo_registro)
    

    # Ejercicio 4B y 4C
    with st.expander("Modificar registro existente"):
        st.subheader("Búsqueda de registros por identificador")

        # Guardo el nombre identificador del dataset actual
        id_dataset = "gbifID" if clave_dataset == 3 else "id"
        buscar_id = st.text_input("Ingrese el ID del registro a editar")

        if st.button("Buscar"):
            # Guardo un DataFrame con todas las filas donde el ID coincide con el ingresado
            resultado = df[df[id_dataset].astype(str) == buscar_id.strip()]

            if not resultado.empty:
                # Guardo el primer registro encontrado para que sea usado en el formulario
                st.session_state["registro_a_editar"] = resultado.iloc[0]
                st.success("Registro encontrado")
            else:
                st.error("El ID ingresado no existe en el dataset")
        
        if "registro_a_editar" in st.session_state:
            registro = st.session_state["registro_a_editar"].to_dict()

            st.subheader("Edición de registro")

            #Formulario para modificar todos los campos
            with st.form(key=f"form_edicion_{clave_dataset}"):
                datos_nuevos = {}

                for columna in df.columns:
                    datos_nuevos[columna] = st.text_input(columna, value=str(registro.get(columna, "")))
                
                if st.form_submit_button("Guardar cambios"):
                    # Valido que los campos utilizando el Ejercicio 4D (primera etapa)
                    es_valido, error = validacion_de_cambios(dataset_actual, registro, datos_nuevos)

                    if es_valido:
                        actualizar_multiples_campos(dataset_actual, id_dataset, buscar_id, datos_nuevos)
                        del st.session_state["registro_a_editar"]

                        # En cambios guardo los valores modificados
                        cambios = {}
                        for clave, valor in registro.items():
                            valor_str = "" if valor == "nan" else str(valor) 
                            if datos_nuevos[clave] != valor_str:
                                cambios[clave] = f"{str(valor_str)} (Antes) → {str(datos_nuevos[clave])} (Despues)"

                        if cambios:
                            st.subheader("Los siguientes campos tienen nuevos valores: ")
                            
                            for col, val in cambios.items():
                                st.write(f"* {col} : {val} ")

                        else:
                            st.warning("No se modifico ningun campo")
                    else:
                        st.error(error)
    

    #Eliminacion de registros, ej 4.D
    st.title("Eliminación de registros")

    #inicio las variables en la sesion para que no se borren
    if "preview" not in st.session_state:
        st.session_state["preview"] = None
    if "df_resultado" not in st.session_state:
        st.session_state["df_resultado"] = None

    #selector de modos de eliminacion
    modo = st.radio("Modo de eliminación",
            [
                "ID único",
                "Valores de columna",
                "Condición"
            ]
        )

    if modo == "ID único":

        #columna_id = st.selectbox("Columna ID",df.columns,key="columna_id")
        valor_id = st.text_input("Valor ID", key="text_valor")

        if valor_id:
            preview, df_resultado = (eliminar_por_id(df,id_dataset,valor_id,))
            #guardo las variables aca para usarlas despues
            st.session_state["preview"] = preview
            st.session_state["df_resultado"] = df_resultado

    elif modo == "Valores de columna":
        columna = st.selectbox("Columna",df.columns,key="columna_valores" )
        valores = st.multiselect("Valores",df[columna].dropna().unique())

        if valores:
            preview, df_resultado = (eliminar_por_valores(df,columna,valores))
            st.session_state["preview"] = preview
            st.session_state["df_resultado"] = df_resultado

    elif modo == "Condición":
        columna = st.selectbox("Columna",df.columns,key="columna_condicion")
        operador = st.selectbox("Operador",["==", "!=", ">", ">=", "<", "<="])

        valor = st.text_input("Valor")

        if valor:
        #intento convertir a numero
            try:
                valor = float(valor)
                #si es un numero, filtro
                preview, df_resultado = (eliminar_por_condicion(df,columna,operador,valor))
                st.session_state["preview"] = preview
                st.session_state["df_resultado"] = df_resultado
            except:
                st.warning(f"El valor ingresado no es numerico")

    #si tengo una preview en la sesion (o sea si ya intente hacer la eliminacion)
    if st.session_state["preview"] is not None:
        #muestro la vista previa y su informacion
        st.subheader("Vista previa")
        st.write(f"Registros afectados: {len(st.session_state['preview'])}")
        #muestro las primeras 50 ocurrencias
        st.dataframe(st.session_state["preview"].head(50))
    else:
        st.subheader("Vista previa")
        st.write(f"Registros afectados: 0")
        st.dataframe()

    #confirmacion de eliminacion
    if st.session_state["preview"] is not None:
        if st.button("Eliminar registros"):
            st.session_state["confirmar_eliminacion"] = True

    if st.session_state.get("confirmar_eliminacion", False):
        
        #saco los datos de la sesion para no perderlos en el rerun
        preview_actual = st.session_state["preview"]
        df_resultado_actual = st.session_state["df_resultado"]
        
        st.warning(f"¿Estás seguro de que querés eliminar {len(preview_actual)} registros?")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Sí, eliminar definitivamente",key="confirmar_si"):
                #Solo si se confirma la eliminacion, se eliminan los registros y se actualiza
                
                path_salida = dataset_actual["PATH_SALIDA"]
                try:
                    #guardo el dataset modificado
                    df_resultado_actual.to_csv(
                        path_salida,
                        sep=dataset_actual["separador"],
                        index=False,
                        encoding=dataset_actual["encoding"]
                    )
                     
                    registrar_en_log(dataset_actual, "ELIMINACION", len(preview_actual))
                    st.success(f"Se eliminaron {len(preview_actual)} registros.")
                    
                    #limpio todo despues de terminar
                    st.session_state["confirmar_eliminacion"] = False
                    st.session_state["preview"] = None
                    st.session_state["df_resultado"] = None
                    
                except Exception as e:
                    registrar_en_log(dataset_actual, "ELIMINACION", len(preview_actual), 1)
                    st.error(f"Error en la eliminacion. No se eliminó ningún registro ({e})")
                    
        with col2:
            if st.button("Cancelar",key="confirmar_no"):
                st.session_state["confirmar_eliminacion"] = False
else:
        st.warning("Por favor, selecciona un dataset en el menú lateral")