"""
Paths Configuration Module

This module defines the single source of truth for all storage locations.
It centralizes all filesystem paths used across Raw, Bronze, Silver, and 
Gold layers, as well as data-quality outputs.

source_raw_path = "../data/source_raw"
bronze_path = "../data/bronze"
silver_path = "../data/silver"
gold_folder_path = "../data/gold"
"""


from pathlib import Path

# Auto-detect the project root directory (the containing pipeline)
CURRENT_FILE_PATH = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE_PATH.parents[2]  # Adjust this if the directory structure changes

DATA_DIR = PROJECT_ROOT / "pipeline" / "data"
SOURCE_RAW_PATH = DATA_DIR / "source_raw"
BRONZE_PATH = DATA_DIR / "bronze"
SILVER_PATH = DATA_DIR / "silver"
GOLD_FOLDER_PATH = DATA_DIR / "gold"
DQ_RESULTS_PATH = DATA_DIR / "dq_results"
LOGS_PATH = DATA_DIR / "logs"

for p in [SOURCE_RAW_PATH, BRONZE_PATH, SILVER_PATH, GOLD_FOLDER_PATH, DQ_RESULTS_PATH, LOGS_PATH]:
    p.mkdir(parents=True, exist_ok=True)