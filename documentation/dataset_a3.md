# Nombre del dataset: iNaturalist Research-grade Observations.

* **Institución proveedora:** iNaturalist.
* **Cantidad de registros:** 1.229.610 registros.
* **Cobertura geográfica:** Global.
* **Cobertura temporal:** 1768-09-17-2026-02-16.
* **Separador de campos utilizado en los archivos:** ",".
* **Codificación de caracteres (encoding):** "UTF-8".
* **Tipo de licencia:** Creative Commons Attribution-NonCommercial License.
* **Frecuencia de actualización:** Semanalmente (weekly).

**Propósito** 

iNaturalist es una red social online donde cualquier persona puede registrar observaciones de la naturaleza. Los miembros registran observaciones por diversas razones, incluyendo participación en proyectos de ciencia ciudadana, proyectos escolares y satisfacción personal.

## Propósito por cada archivo

* **`dna_derived_data.csv: `**
Es un archivo de extensión de datos moleculares. Contiene información sobre secuencias de ADN, amplificaciones o datos genéticos derivados de las muestras recolectadas. Es una extensión muy potente, ya que permite vincular la presencia de un organismo (registrada en observations.csv) con su firma genética única, facilitando análisis de filogenia o identificación de especies por códigos de barras genéticos (DNA barcoding).

* **`eml.xml: `**
 Es la "tarjeta de identidad" del dataset. Contiene los metadatos descriptivos necesarios para que un investigador entienda el contexto de los datos sin necesidad de ver los registros crudos. Aquí se especifica quiénes son los autores, la institución que publica, la metodología de recolección, la cobertura geográfica/temporal y los derechos de uso o licencias.

* **`media.csv: `** 
Es un archivo de extensión multimedia. Contiene los metadatos de los activos digitales asociados a las observaciones (fotografías, audios, videos). En lugar de guardar la imagen en el archivo, guarda la URL o el enlace hacia donde está alojada.

* **`meta.xml: `**
 Es el "mapa técnico" que permite a las máquinas (y a tu código Python) leer los datos. Este archivo le dice al sistema cómo interpretar los archivos CSV/TXT. Define qué separador de columnas se utiliza, si hay encabezados que saltar, qué codificación de caracteres usa el archivo y, lo más importante, mapea qué columna física corresponde a qué término del estándar Darwin Core.

* **`observations.csv:`**
Es el archivo "Core" del dataset. Contiene toda la información fundamental y obligatoria de los registros de biodiversidad. Aquí se registra el "qué, dónde y cuándo": nombre científico (scientificName), fecha del evento (eventDate), ubicación geográfica (decimalLatitude, decimalLongitude), y el identificador único del registro (occurrenceID o gbifID). Sin este archivo, el resto de la información no tendría sentido, ya que es el que registra la existencia del avistamiento.
