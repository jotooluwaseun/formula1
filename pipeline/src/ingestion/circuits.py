"""
Raw (circuits data) to Bronze Ingestion Pipeline

This job implements a Densmore-compliant ingestion flow for the Bronze layer.
It performs the following:

1. Writes the raw circuits data from Source to the Bronze layer retaining its format.
2. Perform no transformations.
"""


import logging
from datetime import datetime
from pyspark.sql import DataFrame
from pipeline.src.spark_session import create_spark_session
from pipeline.src.paths import SOURCE_RAW_PATH, BRONZE_PATH


# ---------- PIPELINE STAGES ----------

def ingest_circuits_data():
    try:
        logging.info("Starting circuits data ingestion from Raw to Bronze.")
        
        # Create isolated SparkSession for this job to avoid shared-state conflicts in concurrent runs
        spark = create_spark_session()
        logging.info("Spark session started for circuits ingestion job.")        
        
        # Read circuits raw data in CSV format
        circuits_raw_df: DataFrame = spark.read.csv(
            str(SOURCE_RAW_PATH / "circuits/circuits.csv")
        )
        
        # Count records and log the count
        logging.info(f"Read {circuits_raw_df.count()} records from circuits raw data.")
        
        # Generate batch folder
        batch_folder = f"ingest_date={datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"
        output_path = BRONZE_PATH / "circuits" / batch_folder

        # Write to Bronze layer in Delta format
        circuits_raw_df.write.format("delta").mode("append").save(
            str(output_path)
        )

        logging.info(f"Successfully ingested circuits data to Bronze layer at path: {output_path}")
    
    finally:
        # Always stop SparkSession to avoid shared-state conflicts in concurrent runs
        spark.stop()
        logging.info("Spark session closed for circuits ingestion job")   
    

# ---------- ORCHESTRATION ---------

def run():
   ingest_circuits_data()   

if __name__ == "__main__":  
    run()
