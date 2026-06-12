## Atributos en orden de "inaturalist"

* **`id`**
  * **Descripción:** Identificador numérico interno y único del registro dentro de la plataforma.
  * **Ejemplo:** `42369866`

* **`occurrenceID`**
  * **Descripción:** Un identificador globalmente único para el registro de ocurrencia o avistamiento.
  * **Ejemplo:** `https://www.inaturalist.org/observations/42369866`

* **`basisOfRecord`**
  * **Descripción:** Indica la naturaleza o el tipo de registro de datos (ej. una observación humana, un espécimen preservado, etc.).
  * **Ejemplo:** `HumanObservation`

* **`modified`**
  * **Descripción:** La fecha y hora más reciente en que se modificó el registro, generalmente en formato ISO 8601.
  * **Ejemplo:** `2020-10-27T19:46:33Z`

* **`institutionCode`**
  * **Descripción:** El nombre (o acrónimo) de la institución, organización o plataforma que custodia el registro.
  * **Ejemplo:** `iNaturalist`

* **`collectionCode`**
  * **Descripción:** El nombre, acrónimo o código que identifica la colección específica de la cual proviene el registro.
  * **Ejemplo:** `Observations`

* **`datasetName`**
  * **Descripción:** El nombre que identifica al conjunto de datos (dataset) del cual deriva el registro.
  * **Ejemplo:** `iNaturalist research-grade observations`

* **`informationWithheld`**
  * **Descripción:** Información adicional que existe pero que ha sido ocultada u omitida intencionalmente en el registro compartido (por ejemplo, para proteger especies amenazadas).
  * **Ejemplo:** `Coordinate uncertainty increased to 29508m to protect threatened taxon`

* **`catalogNumber`**
  * **Descripción:** Un identificador, típicamente alfanumérico, asignado al registro dentro de la colección.
  * **Ejemplo:** `42369866`

* **`references`**
  * **Descripción:** Un enlace URI u otra referencia directa para ver el registro original o sus metadatos.
  * **Ejemplo:** `https://www.inaturalist.org/observations/42369866`

* **`occurrenceRemarks`**
  * **Descripción:** Comentarios, notas o detalles descriptivos adicionales sobre la Ocurrencia (el avistamiento).
  * **Ejemplo:** `Sin datos en esta muestra.`

* **`recordedBy`**
  * **Descripción:** Los nombres de las personas, grupos u organizaciones responsables de documentar el avistamiento original.
  * **Ejemplo:** `Pablo H Capovilla`

* **`recordedByID`**
  * **Descripción:** Un identificador persistente (como un ORCID) de la persona que registró la Ocurrencia.
  * **Ejemplo:** `Sin datos en esta muestra.`

* **`identifiedBy`**
  * **Descripción:** Los nombres de las personas o expertos que asignaron el nombre científico (Taxón) a la Ocurrencia.
  * **Ejemplo:** `Lucas Rubio`

* **`identifiedByID`**
  * **Descripción:** Un identificador persistente de la persona que realizó la identificación taxonómica.
  * **Ejemplo:** `https://orcid.org/0000-0003-0179-3180`

* **`captive`**
  * **Descripción:** Atributo que indica si el organismo es cautivo o cultivado (término muy utilizado en iNaturalist para separarlos de los silvestres).
  * **Ejemplo:** `wild`

* **`eventDate`**
  * **Descripción:** La fecha (y a veces la hora) en la que ocurrió el evento de recolección o avistamiento, recomendada en formato ISO 8601.
  * **Ejemplo:** `2018-03-31T08:09:00-03:00`

* **`eventTime`**
  * **Descripción:** La hora a la que ocurrió el evento de avistamiento.
  * **Ejemplo:** `08:09:00-03:00`

* **`verbatimEventDate`**
  * **Descripción:** La fecha y hora de forma literal o textual, exactamente tal como fue provista por el observador original.
  * **Ejemplo:** `2018/03/31 8:09 AM -0300`

* **`verbatimLocality`**
  * **Descripción:** La descripción textual y literal del lugar del evento, tal como la ingresó el observador.
  * **Ejemplo:** `Gral Obligado, Santa Fe, Argentina`

* **`decimalLatitude`**
  * **Descripción:** La latitud geográfica de la ubicación del avistamiento, expresada en grados decimales.
  * **Ejemplo:** `-28.5015951692`

* **`decimalLongitude`**
  * **Descripción:** La longitud geográfica de la ubicación del avistamiento, expresada en grados decimales.
  * **Ejemplo:** `-59.2650295264`

* **`coordinateUncertaintyInMeters`**
  * **Descripción:** La distancia horizontal en metros que representa el margen de error geométrico o incertidumbre alrededor de las coordenadas dadas.
  * **Ejemplo:** `15`

* **`geodeticDatum`**
  * **Descripción:** El sistema de referencia espacial, elipsoide o modelo matemático sobre el que se basan las coordenadas geográficas.
  * **Ejemplo:** `EPSG:4326`

* **`countryCode`**
  * **Descripción:** El código estándar (ISO 3166-1-alpha-2) del país en el que ocurrió el evento.
  * **Ejemplo:** `AR`

* **`stateProvince`**
  * **Descripción:** El nombre de la región administrativa de primer nivel (provincia, estado, departamento).
  * **Ejemplo:** `Santa Fe`

* **`identificationID`**
  * **Descripción:** Un identificador único para el evento específico de identificación taxonómica en la plataforma.
  * **Ejemplo:** `95899387`

* **`dateIdentified`**
  * **Descripción:** La fecha y hora en que el organismo fue identificado taxonómicamente.
  * **Ejemplo:** `2020-04-17T04:09:14Z`

* **`identificationRemarks`**
  * **Descripción:** Comentarios o notas específicas sobre el proceso de identificación.
  * **Ejemplo:** `Sin datos en esta muestra.`

* **`taxonID`**
  * **Descripción:** Un identificador oficial para el grupo taxonómico referenciado.
  * **Ejemplo:** `15764`

* **`scientificName`**
  * **Descripción:** El nombre científico completo de la especie (u otro nivel taxonómico), idealmente incluyendo el autor.
  * **Ejemplo:** `Thamnophilus doliatus`

* **`taxonRank`**
  * **Descripción:** El rango taxonómico del organismo identificado (por ejemplo: reino, clase, familia, especie, subespecie).
  * **Ejemplo:** `species`

* **`kingdom`**
  * **Descripción:** El nombre científico del Reino taxonómico.
  * **Ejemplo:** `Animalia`

* **`phylum`**
  * **Descripción:** El nombre científico del Filo o División.
  * **Ejemplo:** `Chordata`

* **`class`**
  * **Descripción:** El nombre científico de la Clase.
  * **Ejemplo:** `Aves`

* **`order`**
  * **Descripción:** El nombre científico del Orden.
  * **Ejemplo:** `Passeriformes`

* **`family`**
  * **Descripción:** El nombre científico de la Familia.
  * **Ejemplo:** `Thamnophilidae`

* **`genus`**
  * **Descripción:** El nombre científico del Género.
  * **Ejemplo:** `Thamnophilus`

* **`license`**
  * **Descripción:** La licencia legal o de derechos de uso bajo la cual se comparte el registro.
  * **Ejemplo:** `https://creativecommons.org/licenses/by/4.0/`

* **`rightsHolder`**
  * **Descripción:** La persona u organización que posee o administra los derechos de propiedad intelectual sobre el registro.
  * **Ejemplo:** `Pablo H Capovilla`

* **`inaturalistLogin`**
  * **Descripción:** Nombre de usuario en la plataforma iNaturalist (atributo específico de esta plataforma).
  * **Ejemplo:** `pablohcapovilla`

* **`publishingCountry`**
  * **Descripción:** El código del país desde donde se publicaron u originaron los datos.
  * **Ejemplo:** `AR`

* **`projectId`**
  * **Descripción:** Identificador o enlace de los proyectos específicos (en iNaturalist) a los que este registro está asociado.
  * **Ejemplo:** `https://www.inaturalist.org/projects/global-roadkill-observations`

* **`sex`**
  * **Descripción:** El sexo del individuo o individuos representados en la ocurrencia.
  * **Ejemplo:** `male`

* **`lifeStage`**
  * **Descripción:** La etapa de vida o estadio de desarrollo del organismo al momento del avistamiento.
  * **Ejemplo:** `adult`

* **`reproductiveCondition`**
  * **Descripción:** El estado reproductivo del organismo observado (ej. en floración, en celo, fructificando).
  * **Ejemplo:** `flowers`

* **`vitality`**
  * **Descripción:** El estado vital u orgánico del individuo al momento de la observación (vivo, muerto, etc.).
  * **Ejemplo:** `alive`

* **`dynamicProperties`**
  * **Descripción:** Una lista de propiedades adicionales o medidas estructuradas (frecuentemente en formato JSON) asociadas a la ocurrencia.
  * **Ejemplo:** `{"evidenceOfPresence":"organism"}`