"""
Raw (circuits data) to Bronze Ingestion Pipeline

This job implements a Densmore-compliant ingestion flow for the Bronze layer.
It performs the following:

1. Writes the raw circuits data from Source to the Bronze layer retaining its format.
2. Perform no transformations.
"""


import logging
from pyspark.sql import DataFrame
from pipeline.src.spark_session import create_spark_session
from pipeline.src.paths import SOURCE_RAW_PATH, BRONZE_PATH
from pipeline.src.logging import circuits_ingestion_log

# ---------- PIPELINE STAGES ----------

def ingest_circuits_data():
    logging.info("Starting circuits data ingestion from Raw to Bronze.")
    
    spark = create_spark_session()
      
    
    # Read raw circuits data (in CSV format)
    raw_circuits_df: DataFrame = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(str(SOURCE_RAW_PATH / "circuits/circuits.csv"))
    )
    
    logging.info(f"Read {raw_circuits_df.count()} records from raw circuits data.")
    
    # Write to Bronze layer in CSV format
    raw_circuits_df.write.mode("append").csv(str(BRONZE_PATH / "circuits"))
    
    logging.info("Successfully ingested circuits data to Bronze layer.")
    print(raw_circuits_df.show(5))  # Show sample records for verification
    

# ---------- ORCHESTRATION ---------

def run():
   ingest_circuits_data()   


if __name__ == "__main__":    
    run()


