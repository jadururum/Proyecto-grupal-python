## Justificación de Selección

Para optimizar el procesamiento de los datos y reducir la dimensionalidad de los datasets originales, se aisló un subconjunto de columnas críticas.

### Dimensiones Analíticas Seleccionadas

* **Identidad Biológica:**
    * `scientificName`: Fundamental para agrupar e identificar a cada especie estudiada.
* **Resolución Espacial:**
    * `decimalLatitude` / `latitudeDecimal` y `decimalLongitude` / `longitudeDecimal`: Coordenadas geoespaciales estrictamente necesarias para la visualización en mapas y el análisis de distribución.
    * `country` / `publishingCountry`: Proporciona una escala espacial macro, útil para aplicar filtros estadísticos rápidos y validar la coherencia de las coordenadas (Data Quality).
* **Resolución Temporal:**
    * `eventDate`: Variable que habilita el análisis de series temporales, evaluación de estacionalidad y la evolución histórica de los registros.
* **Trazabilidad y Calidad:**
    * `recordedBy`: Identificar al observador o fuente del registro permite otorgar trazabilidad al dato y evaluar posibles sesgos de muestreo en zonas específicas.

