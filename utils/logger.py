import pathlib

from datetime import datetime
import logging

# Configuración del logger

logs_dir = pathlib.Path("logs")
logs_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")

logging.basicConfig(
    filename=logs_dir / f"log_{timestamp}.log",
    level=logging.INFO, 
    # Opciones: DEBUG, INFO, WARNING, ERROR, CRITICAL son los niveles 
    # de severidad del log
    format="%(asctime)s %(levelname)s %(name)s %(funcName)s - %(message)s",
    force=True # Forzar la creación del archivo de log
)

logger = logging.getLogger("talento_tech")