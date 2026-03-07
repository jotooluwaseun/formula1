from pipeline.src.ingestion.circuits import run as ingestion_run
import logging

class IngestionJob:
    name = "ingestion"
    def run(self):
        logging.info("Running Bronze Circuits ingestion...")
        ingestion_run()
        logging.info("Bronze Circuits ingestion complete.")