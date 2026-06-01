import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset, leer_dataset, eliminar_por_valores, eliminar_por_condicion, eliminar_por_id, mostrar_sidebar
from src.validaciones_individuales import validar_registro, validacion_de_cambios
from src.gestion_de_registros import insertar_registro, actualizar_multiples_campos
from constantes import DATASETS_INFO

# Configuración inicial del sidebar
mostrar_sidebar()
configurar_sidebar()
indicador_sidebar()

st.header("Gestión de registros")
#4A
# Obtengo el dataset elegido
clave_dataset = st.session_state.get("dataset_elegido")

if clave_dataset:
    df = cargar_dataset(clave_dataset)
    dataset_actual = DATASETS_INFO[clave_dataset]

    # Formulario para ingresar un nuevo registro
    with st.expander("Agregar un nuevo registro"):
        with st.form("form_nuevo_registro"):
            scientific_name = st.text_input("Scientific Name")
            family = st.text_input("Family")
            order = st.text_input("Order")
            country_code = st.text_input("Country Code")
            event_date = st.text_input("Event Date (YYYY-MM-DD)")
            lat = st.text_input("Latitud (decimalLatitude)")
            lon = st.text_input("Longitud (decimalLongitude)")
            incertidumbre = st.text_input("Coordinate Uncertainty (m)")

            submit = st.form_submit_button("Insetar registro")
        # Cuando toque el boton de agregar, guardo en un diccionario los datos para agregar
        if submit:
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

            # Validación con funciones de la primera etapa
            if validar_registro(nuevo_registro, dataset_actual):
                try:
                    # Inserción usando la función de gestion_de_registros
                    insertar_registro(dataset_actual)
                    st.success("Registro insertado correctamente")
                except Exception as e:
                    st.error(f"Ocurrió un error al insertar el registro: {e}")
            else:
                st.error("Error en al validación de los datos. Verifique los campos.")
    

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
else:
    st.warning("Por favor, selecciona un dataset en el menú lateral")

#Eliminacion de registros, ej 4.C
st.title("Eliminación de registros")

    #primero pregunto qué dataset se quiere usar
dataset_nombre = st.selectbox("Seleccionar dataset",list(DATASETS_INFO.keys()))
    #me guardo su informacion
info = DATASETS_INFO[dataset_nombre]
    #me guardo el dataset en un dataframe
df = leer_dataset(info)

    #selector de modos de eliminacion
modo = st.radio("Modo de eliminación",
        [
            "ID único",
            "Valores de columna",
            "Condición"
        ]
    )

if modo == "ID único":

    columna_id = st.selectbox("Columna ID",df.columns,key="columna_id")
    valor_id = st.text_input("Valor ID", key="text_valor")

if valor_id:
    preview, df_resultado = (eliminar_por_id(df,columna_id,valor_id,))

elif modo == "Valores de columna":
    columna = st.selectbox("Columna",df.columns,key="columna_valores" )
    valores = st.multiselect("Valores",df[columna].dropna().unique())

    if valores:
        preview, df_resultado = (eliminar_por_valores(df,columna,valores))

elif modo == "Condición":
    columna = st.selectbox("Columna",df.columns,key="columna_condicion")
    operador = st.selectbox("Operador",["==", "!=", ">", ">=", "<", "<="])

    valor = st.text_input("Valor")

    if valor:
    #intento convertir a numero
        try:
            valor = float(valor)
        except:
            pass
        #si es un numero, filtro
        preview, df_resultado = (eliminar_por_condicion(df,columna,operador,valor))

#si tengo una preview (o sea si ya intente hacer la eliminacion)
if "preview" in locals():
    #muestro la vista previa y su informacion
    st.subheader("Vista previa")
    st.write(f"Registros afectados: {len(preview)}")
    #muestro las primeras 50 ocurrencias
    st.dataframe(preview.head(50))

#confirmacion de eliminacion
if st.button("Eliminar registros"):
    st.session_state["confirmar_eliminacion"] = True

if st.session_state.get("confirmar_eliminacion", False):
    st.warning(f"¿Estás seguro de que querés eliminar {len(preview)} registros?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Sí, eliminar definitivamente",key="confirmar_si"):
            #Solo si se confirma la eliminacion, se eliminan los registros y se actualiza en processed_datasets
            df_resultado.to_csv(info["PATH_SALIDA"],sep=info["separador"],index=False,encoding=info["encoding"])
            st.success(f"Se eliminaron {len(preview)} registros.")
            st.session_state["confirmar_eliminacion"] = False
    with col2:
        if st.button("Cancelar",key="confirmar_no"):
            st.session_state["confirmar_eliminacion"] = False