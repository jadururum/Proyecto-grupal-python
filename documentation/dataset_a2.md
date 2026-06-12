# Nombre del dataset: Xeno-canto - Bird sounds from around the world.

* **Institución proveedora:** Xeno-canto Foundation for Nature Sounds.
* **Cantidad de registros:** 13.471 registros.
* **Cobertura geográfica:** Global.
* **Cobertura temporal:** 1900-Actualidad.
* **Separador de campos utilizado en los archivos:** ",".
* **Codificación de caracteres (encoding):** "UTF-8".
* **Tipo de licencia:** Creative Commons Attribution Non Commercial (CC-BY-NC) 4.0 License.
* **Frecuencia de actualización:** No declarada.

**Propósito**

 Proveer acceso abierto a grabaciones de sonidos de aves de todo el mundo, compartidas por una comunidad global de grabadores. El objetivo a largo plazo de Xeno-canto es representar los sonidos de todos los animales, a nivel de subespecie, con toda la variabilidad geográfica y en todas las etapas de desarrollo.

## Propósito por cada archivo

* **`eml.xml:`**
Es la "tarjeta de identidad" del dataset. Contiene los metadatos descriptivos generales: quién publica el dataset (en este caso, la Fundación Xeno-canto), cuál es el propósito de la colección, la metodología utilizada para las grabaciones, la cobertura geográfica y las licencias de uso.

* **`meta.xml:`**
Es el "mapa técnico" que le indica a cualquier software cómo interpretar los archivos de texto. Define qué separador usa cada archivo, qué codificación de caracteres tiene y, lo más importante, mapea qué columna física de cada archivo corresponde a qué término estandarizado del Darwin Core.

* **`Occurrence.txt:`**
Es el corazón del dataset. Contiene los registros principales de cada observación. En este dataset, cada fila representa una grabación de sonido de un ave e incluye información fundamental como el nombre científico de la especie (scientificName), la fecha (eventDate), la ubicación del avistamiento (decimalLatitude, decimalLongitude) y el identificador único del registro.

* **`Multimedia.txt:`**
Contiene los metadatos de los activos digitales vinculados a las observaciones. Se vincula al archivo Occurrence.txt mediante un campo coreid, permitiendo que una misma observación pueda tener múltiples archivos multimedia asociados sin repetir los datos del avistamiento.