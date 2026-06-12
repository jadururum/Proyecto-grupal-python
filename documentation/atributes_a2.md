Markdown

## Atributos en orden de "xenocanto"

* **`id`**
  * **Descripción:** Identificador interno del registro en el archivo, compuesto por el número de grabación y el prefijo XC.
  * **Ejemplo:** `999540@XC`

* **`occurrenceID`**
  * **Descripción:** Identificador global único del registro como URL al portal de Biodiversidad de los Países Bajos.
  * **Ejemplo:** `https://data.biodiversitydata.nl/xeno-canto/observation/XC999540`

* **`catalogNumber`**
  * **Descripción:** Número de catálogo de la grabación en Xeno-canto, con prefijo XC.
  * **Ejemplo:** `XC999540`

* **`basisOfRecord`**
  * **Descripción:** Naturaleza del registro. Indica si fue una observación humana directa o registrada por un dispositivo.
  * **Ejemplo:** `HumanObservation / MachineObservation`

* **`collectionCode`**
  * **Descripción:** Código de la colección a la que pertenece el registro.
  * **Ejemplo:** `Wildlife sounds - Birds`

* **`dynamicProperties`**
  * **Descripción:** Propiedades adicionales del registro en formato JSON, como el dispositivo de grabación y el micrófono utilizado.
  * **Ejemplo:** `{"recordingDevice":"Audiornis 014 & Zoom 4Hn","microphone":"Zoom 4Hn"}`

* **`otherCatalogNumbers`**
  * **Descripción:** Otros números de catálogo o identificadores alternativos asociados al registro.
  * **Ejemplo:** `0 / 4`

* **`genus`**
  * **Descripción:** Género taxonómico del ave registrada.
  * **Ejemplo:** `Elaenia / Vanellus`

* **`specificEpithet`**
  * **Descripción:** Epíteto específico de la especie, segunda parte del nombre binomial.
  * **Ejemplo:** `chilensis / triurus`

* **`infraspecificEpithet`**
  * **Descripción:** Epíteto infraespecífico que identifica la subespecie del organismo registrado.
  * **Ejemplo:** `australis / pallida`

* **`scientificName`**
  * **Descripción:** Nombre científico binomial del taxón registrado.
  * **Ejemplo:** `Elaenia chilensis / Vanellus chilensis`

* **`taxonRank`**
  * **Descripción:** Rango taxonómico del nombre registrado.
  * **Ejemplo:** `species / subspecies`

* **`kingdom`**
  * **Descripción:** Reino taxonómico al que pertenece el organismo.
  * **Ejemplo:** `Animalia`

* **`family`**
  * **Descripción:** Familia taxonómica del organismo registrado.
  * **Ejemplo:** `Tyrannidae / Charadriidae`

* **`higherClassification`**
  * **Descripción:** Clasificación taxonómica completa desde el reino hasta el orden, separada por |.
  * **Ejemplo:** `Animalia|PASSERIFORMES|Tyrannidae`

* **`nomenclaturalCode`**
  * **Descripción:** Código nomenclatural que rige el nombre científico del organismo.
  * **Ejemplo:** `ICZN`

* **`identificationRemarks`**
  * **Descripción:** Comentarios sobre el estado o la certeza de la identificación taxonómica.
  * **Ejemplo:** `identification questioned / identification unconfirmed`

* **`vernacularName`**
  * **Descripción:** Nombre común del ave en inglés.
  * **Ejemplo:** `Chilean Elaenia / Southern Lapwing`

* **`longitudeDecimal`**
  * **Descripción:** Longitud geográfica de la localidad de grabación en grados decimales (WGS84).
  * **Ejemplo:** `-60.6486 / -60.7329`

* **`latitudeDecimal`**
  * **Descripción:** Latitud geográfica de la localidad de grabación en grados decimales (WGS84).
  * **Ejemplo:** `-32.8606 / -32.9019`

* **`geodeticDatum`**
  * **Descripción:** Sistema geodésico de referencia utilizado para las coordenadas geográficas.
  * **Ejemplo:** `WGS84`

* **`country`**
  * **Descripción:** País donde se realizó la grabación.
  * **Ejemplo:** `Argentina`

* **`locality`**
  * **Descripción:** Descripción textual del sitio exacto donde se realizó la grabación.
  * **Ejemplo:** `Victoria, Entre Ríos / Bosque de los Constituyentes, Rosario`

* **`verbatimElevation`**
  * **Descripción:** Elevación del sitio de grabación tal como fue registrada originalmente, con unidad incluida.
  * **Ejemplo:** `10 m / 20 m`

* **`recordedBy`**
  * **Descripción:** Nombre del grabador que realizó la grabación.
  * **Ejemplo:** `Franco Vushurovich / Bernabe Lopez-Lanus`

* **`eventDate`**
  * **Descripción:** Fecha en que se realizó la grabación, en formato ISO 8601.
  * **Ejemplo:** `2025-05-03 / 2025-04-13`

* **`eventTime`**
  * **Descripción:** Hora en que se realizó la grabación, en formato HH:MM.
  * **Ejemplo:** `11:22 / 10:48`

* **`verbatimEventDate`**
  * **Descripción:** Fecha de la grabación tal como fue registrada originalmente en la fuente.
  * **Ejemplo:** `2025-05-03 / 2025-04-13`

* **`fieldNotes`**
  * **Descripción:** Notas descriptivas del grabador sobre el contexto y comportamiento del ave durante la grabación.
  * **Ejemplo:** `Vocalizando a baja altura en el denso albardón de Salix humbltiana`

* **`behavior`**
  * **Descripción:** Comportamiento del ave al momento de la grabación.
  * **Ejemplo:** `call / alarm call, flight call`

* **`sex`**
  * **Descripción:** Sexo del individuo grabado.
  * **Ejemplo:** `undetermined / mixed`

* **`lifeStage`**
  * **Descripción:** Etapa de vida del individuo al momento de la grabación.
  * **Ejemplo:** `uncertain / adult`

* **`preparations`**
  * **Descripción:** Método o condición en que se realizó la grabación.
  * **Ejemplo:** `in the hand / field recording`

* **`references`**
  * **Descripción:** URL de referencia al registro completo en el portal de datos.
  * **Ejemplo:** `https://data.biodiversitydata.nl/xeno-canto/observation/XC999540`

* **`Associated Taxa`**
  * **Descripción:** Lista de taxones presentes como sonidos de fondo en la grabación, separados por |.
  * **Ejemplo:** `has background sounds: Vanellus chilensis|Phacellodomus ruber|Agelaioides badius`

* **`rightsHolder`**
  * **Descripción:** Nombre de la persona que posee los derechos sobre la grabación.
  * **Ejemplo:** `Franco Vushurovich / Bernabe Lopez-Lanus`

* **`license`**
  * **Descripción:** Licencia de uso bajo la cual se comparte la grabación.
  * **Ejemplo:** `CC BY-NC`