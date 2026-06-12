# Nombre del dataset: Colección Ornitológica del IADIZA-CCT CONICET Mendoza: IADIZA-COI.

* **Institución proveedora:** IADIZA CCT CONICET Mendoza.
* **Cantidad de registros:** 2.365 registros.
* **Cobertura geográfica:** La información proviene principalmente de localidades de Argentina y algunos países limítrofes.
* **Cobertura temporal:** Desconocida.
* **Separador de campos utilizado en los archivos:** "\t".
* **Codificación de caracteres (encoding):** "UTF-8".
* **Tipo de licencia:** Creative Commons Attribution Non Commercial 4.0 International.
* **Frecuencia de actualización:** No planeada (notPlanned).

**Propósito**

 El dataset tiene como propósito dar a conocer y hacer accesibles los registros de la Colección Ornitológica del IADIZA-CCT CONICET Mendoza (IADIZA-COI), que alberga especímenes preservados de aves del reino Animalia. Su publicación busca contribuir a la disponibilidad de datos de biodiversidad de Argentina y países limítrofes para su uso en investigación científica, conservación y gestión de recursos naturales.

## Propósito por cada archivo

* **`citations.txt:`**
Especifica cómo se debe citar correctamente este dataset en cualquier trabajo académico o informe.

* **`meta.xml:`**
Es el manual técnico de lectura. Su función es decirle al software (y a tu código Python) cómo interpretar los archivos de texto (.txt). Define el delimitador de campos, la codificación de caracteres y, fundamentalmente, mapea qué columna del archivo occurrence.txt corresponde a qué término del estándar Darwin Core.

* **`metadata.xml:`**
Es el EML (Ecological Metadata Language). Es la "tarjeta de identidad" del dataset. A diferencia del meta.xml (que es técnico), este archivo contiene metadatos descriptivos: autores, institución publicadora (IADIZA-CCT CONICET), metodología, cobertura geográfica y temporal. Permite que un investigador entienda qué está analizando sin necesidad de ver los datos crudos.

* **`multimedia.txt:`**
Actúa como un catálogo de evidencias digitales. Contiene las referencias (URLs) a archivos multimedia vinculados a las ocurrencias (fotografías, audios, documentos). Permite conectar un registro específico con su evidencia visual o sonora.

* **`occurrence.txt:`**
Contiene la tabla principal con todos los registros de ocurrencia (avistamientos). Cada fila representa una observación biológica, incluyendo el nombre científico (scientificName), la fecha (eventDate), la ubicación geográfica (decimalLatitude, decimalLongitude) y el identificador único del registro.

* **`rights.txt:`**
Documenta los aspectos legales y licencias de uso. Define qué está permitido hacer con estos datos (uso comercial, atribución, etc.) y es crucial para cumplir con las normas éticas de uso de datos científicos.

* **`verbatim.txt:`**
Contiene los datos originales en su estado bruto, tal como fueron recolectados o digitalizados antes de cualquier proceso de normalización. Es fundamental para verificar la fuente original de la información y los valores tal cual fueron ingresados.