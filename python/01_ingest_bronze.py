# ============================================
# Script: 01_ingest_bronze.py
# Purpose: Ingest raw CMS Medicare data
#          and land it in Bronze layer
# Author: Sree Kondur
# ============================================

import pandas as pd
import os
import logging
import json
from datetime import datetime

# ---- Logging Setup ------------------------------
logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# ------ Config -----------------------------------------
RAW_DATA_PATH = "data/cms_medicare_raw.csv"
BRONZE_PATH = "bronze/cms_medicare_bronze.csv"
PROFILE_PATH = "bronze/data_profile.json"
CHUNK_SIZE = 100_000 #process 100k rows at a time

def profile_data(df: pd.DataFrame) -> dict:
    """Generate data profile report"""
    profile = {
        "ingestion_timestamp": datetime.now().isoformat(),
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "null_counts": df.isnull().sum().to_dict(),
        "null_percentages": (df.isnull().sum() / len(df) * 100).round(2).to_dict(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "sample_values": {col: df[col].dropna().head(3).tolist()
                          for col in df.columns}
    }
    return profile

def ingest_bronze():
    """Main ingestion function"""
    logger.info("=" * 50)
    logger.info("Starting Bronze ingestion")
    logger.info("=" * 50)

    # Check if source file exists
    if not os.path.exists(RAW_DATA_PATH):
        logger.error(f"Source file not found: {RAW_DATA_PATH}")
        raise FileNotFoundError(f"Source file not found: {RAW_DATA_PATH}")
    
    print("📥 Reading CMS Medicare data...")
    logger.info(f"Reading from: {RAW_DATA_PATH}")

    # Read in chunks(3GB file needs chunking!)
    chunks =[]
    chunk_count = 0

    for chunk in pd.read_csv(RAW_DATA_PATH, chunksize=CHUNK_SIZE, low_memory=False):
        chunks.append(chunk)
        chunk_count += 1
        if chunk_count % 5 == 0:
            print(f"   ✅ Processed {chunk_count * CHUNK_SIZE:,} rows...")

    print("🔗 Combining chunks...")
    df = pd.concat(chunks, ignore_index=True)


    total_rows = len(df)
    print(f"✅ Total rows loaded: {total_rows:,}")
    logger.info(f"Total rows loaded: {total_rows:,}")

    # ── Data Profiling ────────────────────────
    print("\n📊 Generating data profile...")
    profile = profile_data(df)

    # Save profile
    with open(PROFILE_PATH, 'w') as f:
        json.dump(profile, f, indent=4, default=str)
    print(f"✅ Profile saved to: {PROFILE_PATH}")

    # Print quick summary
    print("\n" + "=" * 50)
    print("📋 DATA PROFILE SUMMARY")
    print("=" * 50)
    print(f"Total Rows:     {profile['total_rows']:,}")
    print(f"Total Columns:  {profile['total_columns']}")
    print(f"Columns: {list(df.columns)}")
    print("\nNull Percentages:")
    for col, pct in profile['null_percentages'].items():
        if pct > 0:
            print(f"   ⚠️  {col}: {pct}% nulls")

    # ── Land in Bronze ────────────────────────
    print(f"\n📤 Landing data in Bronze layer...")
    df.to_csv(BRONZE_PATH, index=False)
    print(f"✅ Bronze file saved: {BRONZE_PATH}")
    logger.info(f"Bronze file saved: {BRONZE_PATH}")

    print("\n🎉 Bronze ingestion complete!")
    logger.info("Bronze ingestion complete!")

    return df, profile

if __name__ == "__main__":
    df, profile = ingest_bronze()
    