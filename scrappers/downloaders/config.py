"""
Configuración para descargadores de listas de sanciones
Este archivo contiene todas las direcciones, nombres de archivos y configuraciones
que necesita el Robot Cartero para hacer su trabajo correctamente.
"""

import os

# Configuración de rutas - Aquí le decimos al robot dónde guardar los archivos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SANCTIONS_DATA_DIR = os.path.join(BASE_DIR, "sanctions_data")

# URLs de fuentes oficiales - Las direcciones de internet donde están las listas
DOWNLOAD_CONFIG = {
    "OFAC": {
        "sdn_url": "https://www.treasury.gov/ofac/downloads/sdn.csv",
        "output_filename": "sdn.csv",
        "separator": ",",
        "min_size_mb": 1.0
    },
    "EU": {
        "urls": [
            "https://webgate.ec.europa.eu/europeaid/fsd/fsf/public/files/csvFullSanctionsList_1_1/content?token=dG9rZW4tMjAxNw",
            "https://webgate.ec.europa.eu/europeaid/fsd/fsf/public/files/csvFullSanctionsList/content?token=dG9rZW4tMjAxNw",
            "https://ec.europa.eu/info/files/consolidated-list-persons-groups-and-entities-subject-eu-financial-sanctions_en"
        ],
        "output_filename": "eu_sanctions_latest.csv",
        "separator": ";",
        "min_size_mb": 0.5
    },
    "HEADERS": {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/csv,application/csv,text/plain,*/*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive'
    },
    "TIMEOUT": 30
}