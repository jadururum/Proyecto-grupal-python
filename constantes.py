from pathlib import Path

BASE = Path(__file__).parent 

# Constantes

DATASETS_INFO = {
    1 : {
        "nombre" : "xenocanto",
        "PATH" : BASE / "raw_datasets" / "xenocanto" / "Occurrence.txt",
        "PATH_SALIDA": Path('..') / "processed_datasets" / "xenocanto" / "occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 13471,
        "atributos_fechas": ["eventDate", "verbatimEventDate"],
        "formato_fecha":"%Y-%m-%d"
    },
    2 : {
        "nombre" : "iNaturalist",
        "PATH" : BASE/"raw_datasets" /"inaturalist"/"observations.csv",
        "PATH_SALIDA": Path('..') / "processed_datasets" / "iNaturalist" / "observations.csv",
        "encoding" : "UTF-8",
        "separador" : ",",
        "cant" : 1229610,
        "atributos_fechas": ["eventDate","dateIdentified","modified"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z"
    },
    3 : {
        "nombre" : "IADIZA",
        "PATH" : BASE/"raw_datasets" /"iadiza"/"occurrence.txt",
        "PATH_SALIDA": Path('..') / "processed_datasets" / "IADIZA" / "occurrence.txt",
        "encoding" : "UTF-8",
        "separador" : "\t",
        "cant" : 2365,
        "atributos_fechas": ["eventDate","dateIdentified","modified","georeferencedDate"],
        "formato_fecha":"%Y-%m-%dT%H:%M:%S%z"
    },
}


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
    "xenocanto": {
        "catalogNumber" : "XC999540",
        "basisOfRecord" : "HumanObservation / MachineObservation",
        "collectionCode": "Wildlife sounds - Birds",
        "genus": "Elaenia / Vanellus"
    },
    "inaturalist": {
        "modified": "2020-10-27T19:46:33Z",
        "collectionCode": "Observations",
        "catalogNumber": "42369866",
        "identifiedBy": "Lucas Rubio",
        "captive": "wild"
    },
    "iadiza": {
        "collectionCode": "COI",
        "basisOfRecord" : "PRESERVED_SPECIMEN",
        "recordedBy" : "R.G. Spurr / Miguel I. Christie",
        "occurrenceStatus" : "PRESENT",
        "continent" : "SOUTH_AMERICA"
    }
}
