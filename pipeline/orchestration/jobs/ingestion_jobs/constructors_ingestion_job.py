import logging
from pipeline.src.ingestion.constructors import run as ingestion_run

class ConstructorsIngestionJob:
    name = "Constructors Ingestion"
    def run(self):
        logging.info("Running Bronze Constructors Ingestion...")
        ingestion_run()
        logging.info("Bronze Constructors Ingestion complete.")
        