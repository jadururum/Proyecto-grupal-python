from pathlib import Path

BASE = Path(__file__).parent 

# Constantes

DATASETS_INFO = {
    1 : {
        "nombre" : "xenocanto",
        "PATH" : BASE / "raw_datasets" / "xenocanto" / "Occurrence.txt",
        "PATH_SALIDA": BASE / "processed_datasets" / "xenocanto" / "occurrence.txt",
        "PATH_MEDIA" : BASE / "raw_datasets" / "xenocanto" / "Multimedia.txt",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 13471,
        "atributos_fechas": ["eventDate", "verbatimEventDate"],
        "formato_fecha":"%Y-%m-%d",
        "col_lat": "latitudeDecimal",
        "col_lon": "longitudeDecimal",
        "col_fecha": "eventDate"
    },
    2 : {
        "nombre" : "iNaturalist",
        "PATH" : BASE/"raw_datasets" /"inaturalist"/"observations.csv",
        "PATH_SALIDA": BASE / "processed_datasets" / "iNaturalist" / "observations.csv",
        "PATH_MEDIA" : BASE / "raw_datasets" / "iNaturalist" / "media.csv",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 1229610,
        "atributos_fechas": ["eventDate","dateIdentified","modified"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z",
        "col_lat": "decimalLatitude",
        "col_lon": "decimalLongitude",
        "col_fecha": "eventDate"
    },
    3 : {
        "nombre" : "IADIZA",
        "PATH" : BASE/"raw_datasets" /"iadiza"/"occurrence.txt",
        "PATH_SALIDA": BASE / "processed_datasets" / "iadiza" / "occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : "\t",
        "cant" : 2365,
        "atributos_fechas": ["eventDate","dateIdentified","modified","georeferencedDate"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z",
        "col_lat": "decimalLatitude",
        "col_lon": "decimalLongitude",
        "col_fecha": "eventDate"
    },
}

PATH_LOG = BASE/"logs"/"operations.log"

#Constante con los codigos alfa 2 de todos los paises posibles, se usa solo para el ejercicio 3E
CODIGOS_PAISES = ["AD", "AE", "AF", "AG", "AI", "AL", "AM", "AO", "AQ", "AR", "AS", "AT", "AU", "AW", "AX", "AZ", 
                "BA", "BB", "BD", "BE", "BF", "BG", "BH", "BI", "BJ", "BL", "BM", "BN", "BO", "BQ", "BR", "BS", "BT", "BV", "BW", "BY", "BZ", 
                "CA", "CC", "CD", "CF", "CG", "CH", "CI", "CK", "CL", "CM", "CN", "CO", "CR", "CU", "CV", "CW", "CX", "CY", "CZ", "DE", "DJ", "DK", "DM", "DO", "DZ", "EC", "EE", "EG", "EH", "ER", "ES", "ET", 
                "FI", "FJ", "FK", "FM", "FO", "FR", "GA", "GB", "GD", "GE", "GF", "GG", "GH", "GI", "GL", "GM", "GN", "GP", "GQ", "GR", "GS", "GT", "GU", "GW", "GY", "HK", "HM", "HN", "HR", "HT", "HU", 
                "ID", "IE", "IL", "IM", "IN", "IO", "IQ", "IR", "IS", "IT", "JE", "JM", "JO", "JP", "KE", "KG", "KH", "KI", "KM", "KN", "KP", "KR", "KW", "KY", "KZ", "LA", "LB", "LC", "LI", "LK", "LR", "LS", "LT", 
                "LU", "LV", "LY", "MA", "MC", "MD", "ME", "MF", "MG", "MH", "MK", "ML", "MM", "MN", "MO", "MP", "MQ", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY", "MZ", "NA", "NC", "NE", "NF", "NG", "NI", "NL", 
                "NO", "NP", "NR", "NU", "NZ", "OM", "PA", "PE", "PF", "PG", "PH", "PK", "PL", "PM", "PN", "PR", "PS", "PT", "PW", "PY", "QA", "RE", "RO", "RS", "RU", "RW", "SA", "SB", "SC", "SD", "SE", "SG", "SH", 
                "SI", "SJ", "SK", "SL", "SM", "SN", "SO", "SR", "SS", "ST", "SV", "SX", "SY", "SZ", "TC", "TD", "TF", "TG", "TH", "TJ", "TK", "TL", "TM", "TN", "TO", "TR", "TT", "TV", "TW", "TZ", "UA", "UG", "UM", 
                "US", "UY", "UZ", "VA", "VC", "VE", "VG", "VI", "VN", "VU", "WF", "WS", "YE", "YT", "ZA", "ZM", "ZW"]

#Constantes
LAT = {"MIN" : -90, "MAX" : 90} 
LON = {"MIN" : -180, "MAX" : 180}  

#constantes de latitud y longitud max y min de sudamerica(aproximadas)
LAT_MIN = -56
LAT_MAX = 13
LON_MIN = -81
LON_MAX = -34

Datasets = {
    "iadiza": {
        "gbifID": None,
        "accessRights": None,
        "bibliographicCitation": None,
        "language": None,
        "license": None,
        "modified": None,
        "publisher": None,
        "references": None,
        "rightsHolder": None,
        "type": None,
        "institutionID": None,
        "collectionID": None,
        "datasetID": None,
        "institutionCode": "IADIZA",
        "collectionCode": "COI",
        "basisOfRecord": None,
        "recordedBy": None,
        "recordedByID": None,
        "occurrenceStatus": None,
        "continent": None,
        "country": None,
        "stateProvince": None,
        "county": None,
        "locality": None,
        "decimalLatitude": None,
        "decimalLongitude": None,
        "coordinateUncertaintyInMeters": None,
        "eventDate": None,
        "eventTime": None,
        "scientificName": None,
        "taxonRank": None,
        "kingdom": None,
        "phylum": None,
        "class": None,
        "order": None,
        "family": None,
        "genus": None,
        "specificEpithet": None
    },
    "xenocanto": {
        "id": None,
        "occurrenceID": None,
        "catalogNumber": None,
        "basisOfRecord": None,
        "collectionCode": None,
        "dynamicProperties": None,
        "otherCatalogNumbers": None,
        "genus": None,
        "specificEpithet": None,
        "infraspecificEpithet": None,
        "scientificName": None,
        "taxonRank": None,
        "kingdom": None,
        "phylum": None,
        "class": None,
        "order": None,
        "family": None,
        "higherClassification": None,
        "recordedBy": None,
        "recordedByID": None,
        "country": None,
        "stateProvince": None,
        "locality": None,
        "decimalLatitude": None,
        "decimalLongitude": None,
        "eventDate": None,
        "eventTime": None,
        "license": None,
        "rightsHolder": None,
        "references": None,
        "associatedMedia": None
    },
    "inaturalist": {
        "id": None,
        "occurrenceID": None,
        "basisOfRecord": None,
        "modified": None,
        "institutionCode": "iNaturalist",
        "collectionCode": "Observations",
        "datasetName": None,
        "datasetID": None,
        "informationWithheld": None,
        "catalogNumber": None,
        "references": None,
        "occurrenceRemarks": None,
        "recordedBy": None,
        "recordedByID": None,
        "identifiedBy": None,
        "identifiedByID": None,
        "license": None,
        "rightsHolder": None,
        "eventDate": None,
        "eventTime": None,
        "country": None,
        "stateProvince": None,
        "county": None,
        "locality": None,
        "decimalLatitude": None,
        "decimalLongitude": None,
        "coordinateUncertaintyInMeters": None,
        "scientificName": None,
        "taxonRank": None,
        "kingdom": None,
        "phylum": None,
        "class": None,
        "order": None,
        "family": None,
        "genus": None,
        "specificEpithet": None,
        "infraspecificEpithet": None
    }
}

