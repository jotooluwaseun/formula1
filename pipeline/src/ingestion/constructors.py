"""
Raw (constructors data) to Bronze Ingestion Pipeline

This job implements a Densmore-compliant ingestion flow for the Bronze layer.
It performs the following:

1. Writes the raw constructors data from Source to the Bronze layer retaining its format.
2. Perform no transformations.
"""


import logging
from datetime import datetime
from pyspark.sql import DataFrame
from pipeline.src.spark_session import create_spark_session
from pipeline.src.paths import SOURCE_RAW_PATH, BRONZE_PATH, LOGS_PATH


# ---------- PIPELINE STAGES ----------

def ingest_constructors_data():
    logging.info("Starting constructors data ingestion from Raw to Bronze.")
    
    # Create isolated SparkSession for this job to avoid shared-state conflicts in concurrent runs
    spark = create_spark_session() 
    logging.info("Spark session started for constructors ingestion job.")        
    
    try:
        # Read constructors raw data in JSON format
        constructors_raw_df: DataFrame = spark.read.csv(
            str(SOURCE_RAW_PATH / "constructors/constructors.json")
        )
        
        # Count records and log the count
        logging.info(f"Read {constructors_raw_df.count()} records from constructors raw data.")
        
        # Generate batch folder
        batch_folder = f"ingest_date={datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"
        output_path = BRONZE_PATH / "constructors" / batch_folder

        # Write to Bronze layer in Delta format
        constructors_raw_df.write.format("delta").mode("append").save(
            str(output_path)
        )

        logging.info(f"Successfully ingested constructors data to Bronze layer {output_path}") 

    finally:
        # Always stop SparkSession to avoid shared-state conflicts in concurrent runs
        spark.stop()
        logging.info("Spark session closed for constructors ingestion job.")       
    

# ---------- ORCHESTRATION ---------

def run():
   ingest_constructors_data()   

if __name__ == "__main__":      
    run()
