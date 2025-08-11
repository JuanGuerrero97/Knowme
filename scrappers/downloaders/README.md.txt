# Descargadores de Listas de Sanciones

Este módulo mantiene actualizadas las listas oficiales de sanciones necesarias para los scrapers del proyecto.

##  Descripción

El módulo de descargadores automatiza la obtención de las listas más recientes de sanciones desde fuentes oficiales, garantizando que todos los scrapers del proyecto trabajen con información actualizada y confiable.

##  Archivos Descargados

- `sdn.csv`: Lista SDN de OFAC (Estados Unidos)
- `eu_sanctions_latest.csv`: Lista consolidada de sanciones de la Unión Europea

##  Uso Básico

```python
from scrappers.downloaders import SanctionsCSVDownloader

# Descargar todas las listas automáticamente
downloader = SanctionsCSVDownloader()
downloader.run()

# Los archivos se guardan automáticamente en sanctions_data/