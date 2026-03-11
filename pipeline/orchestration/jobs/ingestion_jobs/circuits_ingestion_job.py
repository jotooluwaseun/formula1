import logging
from pipeline.src.ingestion.circuits import run as ingestion_run

class CircuitsIngestionJob:
    name = "Circuits Ingestion"
    def run(self):
        logging.info("Running Bronze Circuits Ingestion...")
        ingestion_run()
        logging.info("Bronze Circuits Ingestion complete.")
