#!/usr/bin/env python3
"""
Script simplificado para descargar archivos CSV de sanciones
- OFAC: sdn.csv (para UniversalModularSDNChecker)
- UE: eu_sanctions_latest.csv (para UniversalModularEUChecker)
Los archivos se sobrescriben en cada ejecución.
"""

import os
import time
import requests
from datetime import datetime

class SanctionsCSVDownloader:
    def __init__(self, download_folder="sanctions_data"):
        """
        Inicializa el descargador de listas de sanciones CSV
        
        Args:
            download_folder (str): Carpeta donde guardar los archivos
        """
        self.download_folder = os.path.abspath(download_folder)
        if not os.path.exists(self.download_folder):
            os.makedirs(self.download_folder)
    
    def download_ofac_sdn(self):
        """
        Descarga el archivo SDN de OFAC como sdn.csv
        """
        print("📥 Descargando archivo OFAC SDN...")
        
        url = "https://www.treasury.gov/ofac/downloads/sdn.csv"
        output_filename = "sdn.csv"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/csv,application/csv,text/plain,*/*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive'
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=30)
            
            if response.status_code == 200:
                filepath = os.path.join(self.download_folder, output_filename)
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                size = len(response.content) / (1024 * 1024)  # MB
                print(f"  ✅ {output_filename} descargado ({size:.2f} MB)")
                
                # Validación básica
                if size > 0.1:  # Al menos 100KB
                    return True
                else:
                    print(f"  ⚠️  Archivo muy pequeño, posible error")
                    return False
                    
            else:
                print(f"  ❌ Error HTTP {response.status_code}")
                return False
                
        except Exception as e:
            print(f"  ❌ Error descargando OFAC: {str(e)}")
            return False
    
    def download_eu_sanctions(self):
        """
        Descarga el archivo de sanciones de la UE como eu_sanctions_latest.csv
        """
        print("📥 Descargando archivo UE...")
        
        # URLs de respaldo para la UE
        urls = [
            "https://webgate.ec.europa.eu/europeaid/fsd/fsf/public/files/csvFullSanctionsList_1_1/content?token=dG9rZW4tMjAxNw",
            "https://webgate.ec.europa.eu/europeaid/fsd/fsf/public/files/csvFullSanctionsList/content?token=dG9rZW4tMjAxNw",
            "https://ec.europa.eu/info/files/consolidated-list-persons-groups-and-entities-subject-eu-financial-sanctions_en"
        ]
        
        output_filename = "eu_sanctions_latest.csv"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/csv,application/csv,text/plain,*/*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive'
        }
        
        for i, url in enumerate(urls, 1):
            try:
                print(f"  Intentando URL {i}/{len(urls)}...")
                response = requests.get(url, headers=headers, timeout=30, allow_redirects=True)
                
                if response.status_code == 200 and len(response.content) > 10000:  # Al menos 10KB
                    filepath = os.path.join(self.download_folder, output_filename)
                    
                    with open(filepath, 'wb') as f:
                        f.write(response.content)
                    
                    size = len(response.content) / (1024 * 1024)  # MB
                    print(f"  ✅ {output_filename} descargado ({size:.2f} MB)")
                    return True
                    
                else:
                    print(f"  ⚠️  URL {i} falló: HTTP {response.status_code} o archivo muy pequeño")
                    
            except Exception as e:
                print(f"  ⚠️  Error con URL {i}: {str(e)}")
        
        print("  ❌ No se pudo descargar desde ninguna URL")
        return False
    
    def validate_files(self):
        """
        Valida que los archivos descargados sean correctos
        """
        print("\n🔍 Validando archivos...")
        
        files_to_check = {
            "sdn.csv": {"separator": ",", "min_size_mb": 1.0},
            "eu_sanctions_latest.csv": {"separator": ";", "min_size_mb": 0.5}
        }
        
        validation_results = {}
        
        for filename, config in files_to_check.items():
            filepath = os.path.join(self.download_folder, filename)
            
            if not os.path.exists(filepath):
                print(f"  ❌ {filename}: No existe")
                validation_results[filename] = False
                continue
            
            try:
                # Verificar tamaño
                size_mb = os.path.getsize(filepath) / (1024 * 1024)
                if size_mb < config["min_size_mb"]:
                    print(f"  ❌ {filename}: Muy pequeño ({size_mb:.2f} MB)")
                    validation_results[filename] = False
                    continue
                
                # Verificar contenido
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    first_line = f.readline().strip()
                    second_line = f.readline().strip()
                
                # Verificar que tenga el separador correcto
                separator = config["separator"]
                if separator in first_line and separator in second_line:
                    print(f"  ✅ {filename}: Válido ({size_mb:.2f} MB)")
                    validation_results[filename] = True
                else:
                    print(f"  ❌ {filename}: Formato incorrecto (sin separador '{separator}')")
                    validation_results[filename] = False
                    
            except Exception as e:
                print(f"  ❌ {filename}: Error de validación - {str(e)}")
                validation_results[filename] = False
        
        return validation_results
    
    def show_file_info(self):
        """
        Muestra información de los archivos descargados
        """
        print("\n📋 ARCHIVOS DESCARGADOS:")
        print("=" * 40)
        
        files_info = [
            {
                "filename": "sdn.csv",
                "description": "Lista SDN de OFAC",
                "usage": "UniversalModularSDNChecker('sdn.csv')"
            },
            {
                "filename": "eu_sanctions_latest.csv", 
                "description": "Lista de sanciones UE",
                "usage": "UniversalModularEUChecker('eu_sanctions_latest.csv')"
            }
        ]
        
        for info in files_info:
            filepath = os.path.join(self.download_folder, info["filename"])
            
            if os.path.exists(filepath):
                size_mb = os.path.getsize(filepath) / (1024 * 1024)
                mod_time = datetime.fromtimestamp(os.path.getmtime(filepath))
                
                print(f"\n📄 {info['filename']}")
                print(f"   Descripción: {info['description']}")
                print(f"   Tamaño: {size_mb:.2f} MB")
                print(f"   Actualizado: {mod_time.strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"   Uso: {info['usage']}")
            else:
                print(f"\n❌ {info['filename']}: No descargado")
    
    def run(self):
        """
        Ejecuta el proceso completo de descarga
        """
        print("🚀 DESCARGADOR DE LISTAS DE SANCIONES")
        print("=" * 50)
        print(f"📁 Carpeta: {self.download_folder}")
        print("📋 Archivos objetivo:")
        print("   • sdn.csv (OFAC)")
        print("   • eu_sanctions_latest.csv (UE)")
        print("⚠️  Los archivos existentes serán SOBRESCRITOS")
        print("=" * 50)
        
        # Contadores de éxito
        downloads_successful = 0
        total_downloads = 2
        
        try:
            # Descargar OFAC
            print("\n1️⃣  DESCARGANDO OFAC...")
            if self.download_ofac_sdn():
                downloads_successful += 1
            
            # Descargar UE
            print("\n2️⃣  DESCARGANDO UE...")
            if self.download_eu_sanctions():
                downloads_successful += 1
            
            # Validar archivos
            validation_results = self.validate_files()
            
            # Mostrar información
            self.show_file_info()
            
            # Resumen final
            print(f"\n🎯 RESUMEN:")
            print(f"   Descargas exitosas: {downloads_successful}/{total_downloads}")
            
            valid_files = sum(1 for v in validation_results.values() if v)
            print(f"   Archivos válidos: {valid_files}/{len(validation_results)}")
            
            if downloads_successful == total_downloads and valid_files == len(validation_results):
                print("\n🎉 ¡PROCESO COMPLETADO EXITOSAMENTE!")
                print("   ✅ Ambos archivos descargados y validados")
                print("   ✅ Scripts de verificación listos para usar")
            elif downloads_successful > 0:
                print("\n⚠️  PROCESO PARCIALMENTE EXITOSO")
                print("   ℹ️  Algunos archivos pueden estar disponibles")
            else:
                print("\n❌ PROCESO FALLÓ")
                print("   ❌ No se pudo descargar ningún archivo")
            
        except KeyboardInterrupt:
            print("\n⚠️  Proceso interrumpido por el usuario")
        except Exception as e:
            print(f"\n❌ Error general: {str(e)}")

def main():
    """Función principal"""
    print("📊 Descargador Simplificado de Listas CSV de Sanciones")
    print("🎯 Solo archivos esenciales: OFAC SDN + UE")
    print()
    
    downloader = SanctionsCSVDownloader()
    downloader.run()
    
    print(f"\n📁 Archivos guardados en: {downloader.download_folder}")
    print("🔄 Ejecutar nuevamente para actualizar archivos")

if __name__ == "__main__":
    main()