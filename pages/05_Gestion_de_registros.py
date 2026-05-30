import streamlit as st
from src.utilidades import configurar_sidebar, indicador_sidebar, cargar_dataset
from src.validaciones_individuales import validar_registro, validacion_de_cambios
from src.gestion_de_registros import insertar_registro, actualizar_multiples_campos
from constantes import DATASETS_INFO

# Configuración inicial del sidebar
configurar_sidebar()
indicador_sidebar()

st.header("Gestión de registros")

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
