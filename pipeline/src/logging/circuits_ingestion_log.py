import logging
from pipeline.src.paths import LOGS_PATH

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(str(LOGS_PATH / "circuits_ingestion.log")),
        logging.StreamHandler()
    ],
    force=True
)