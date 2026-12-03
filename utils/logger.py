import logging
import pathlib
from datetime import datetime

# =====================================================================
# CONFIGURACIÓN CENTRALIZADA DE LOGGING
# =====================================================================

# Creamos el directorio 'logs/' en la raíz del proyecto si no existe
logs_dir = pathlib.Path("logs")
logs_dir.mkdir(exist_ok=True)

# Generamos un sello de tiempo único por ejecución para no sobrescribir logs anteriores
timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")
log_file = logs_dir / f"log_{timestamp}.log"

# Configuramos el manejador de archivo con UTF-8 (para soportar tildes/ñ) y
# delay=True (evita crear archivos vacíos de 0 bytes si no se registran eventos)
file_handler = logging.FileHandler(log_file, encoding="utf-8", delay=True)

logging.basicConfig(
    level=logging.INFO,  # Niveles disponibles: DEBUG, INFO, WARNING, ERROR, CRITICAL
    format="%(asctime)s | %(levelname)s | %(name)s | %(funcName)s - %(message)s",
    handlers=[file_handler],
    force=True,  # Sobrescribe configuraciones previas de logging que pueda traer Pytest
)

# Instancia del logger que importarán todos los archivos de tests
logger = logging.getLogger("talento_tech")