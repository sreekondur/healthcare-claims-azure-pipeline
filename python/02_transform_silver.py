# ============================================
# Script: 02_transform_silver.py
# Purpose: Transform Bronze CMS data into
#          clean Silver layer using Pandas
# Author: Sree Kondur
# ============================================

import pandas as pd
import os
import logging
from datetime import datetime

# ── Logging Setup ────────────────────────────
logging.basicConfig(
    filename='logs/silver_transform.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ── Config ───────────────────────────────────
BRONZE_PATH = "bronze/cms_medicare_bronze.csv"
SILVER_PATH = "silver/cms_medicare_silver.csv"
CHUNK_SIZE  = 500_000

# ── Column Mapping ────────────────────────────
COLUMN_MAPPING = {
    "Rndrng_NPI":                    "provider_npi",
    "Rndrng_Prvdr_Last_Org_Name":    "provider_last_name",
    "Rndrng_Prvdr_First_Name":       "provider_first_name",
    "Rndrng_Prvdr_MI":               "provider_middle_initial",
    "Rndrng_Prvdr_Crdntls":          "provider_credentials",
    "Rndrng_Prvdr_Ent_Cd":           "provider_entity_code",
    "Rndrng_Prvdr_St1":              "provider_address",
    "Rndrng_Prvdr_St2":              "provider_address2",
    "Rndrng_Prvdr_City":             "provider_city",
    "Rndrng_Prvdr_State_Abrvtn":     "provider_state",
    "Rndrng_Prvdr_State_FIPS":       "provider_state_fips",
    "Rndrng_Prvdr_Zip5":             "provider_zip",
    "Rndrng_Prvdr_RUCA":             "provider_ruca_code",
    "Rndrng_Prvdr_RUCA_Desc":        "provider_ruca_desc",
    "Rndrng_Prvdr_Cntry":            "provider_country",
    "Rndrng_Prvdr_Type":             "provider_type",
    "Rndrng_Prvdr_Mdcr_Prtcptg_Ind": "medicare_participating_flag",
    "HCPCS_Cd":                      "hcpcs_code",
    "HCPCS_Desc":                    "hcpcs_description",
    "HCPCS_Drug_Ind":                "drug_indicator",
    "Place_Of_Srvc":                 "place_of_service",
    "Tot_Benes":                     "total_beneficiaries",
    "Tot_Srvcs":                     "total_services",
    "Tot_Bene_Day_Srvcs":            "total_beneficiary_days",
    "Avg_Sbmtd_Chrg":               "avg_submitted_charge",
    "Avg_Mdcr_Alowd_Amt":           "avg_medicare_allowed_amt",
    "Avg_Mdcr_Pymt_Amt":            "avg_medicare_payment",
    "Avg_Mdcr_Stdzd_Amt":           "avg_medicare_standardized_amt"
}

def transform_chunk(df):
    """Apply all transformations to a chunk"""

    # Rename columns
    df = df.rename(columns=COLUMN_MAPPING)

    # Fill nulls
    df["provider_first_name"]     = df["provider_first_name"].fillna("UNKNOWN")
    df["provider_middle_initial"] = df["provider_middle_initial"].fillna("N/A")
    df["provider_credentials"]    = df["provider_credentials"].fillna("NOT_LISTED")
    df["provider_address2"]       = df["provider_address2"].fillna("N/A")
    df["provider_ruca_code"]      = df["provider_ruca_code"].fillna(0)
    df["provider_ruca_desc"]