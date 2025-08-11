# Aquí vive el Robot Cartero para descargar listas de sanciones
from .sanctions_downloader import SanctionsCSVDownloader

# Esta es la versión de nuestro robot
__version__ = "1.0.0"

# Estas son las herramientas que otros pueden usar
__all__ = ["SanctionsCSVDownloader"]