# ============================================
# Script: 03_build_gold.py
# Purpose: Build Gold layer analytics tables
#          from Silver CMS Medicare data
# Author: Sree Kondur
# ============================================

import pandas as pd
import os
import logging
from datetime import datetime

# ── Logging Setup ────────────────────────────
logging.basicConfig(
    filename='logs/gold_build.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ── Config ───────────────────────────────────
SILVER_PATH = "silver/cms_medicare_silver.csv"
GOLD_PATH   = "gold/"
CHUNK_SIZE  = 500_000

def load_silver():
    """Load silver data in chunks and combine"""
    print("📥 Loading Silver data...")
    chunks = []
    chunk_count = 0

    for chunk in pd.read_csv(SILVER_PATH, chunksize=CHUNK_SIZE, low_memory=False):
        chunks.append(chunk)
        chunk_count += 1
        print(f"   ✅ Loaded chunk {chunk_count} — {chunk_count * CHUNK_SIZE:,} rows...")

    df = pd.concat(chunks, ignore_index=True)
    print(f"✅ Silver data loaded: {len(df):,} rows\n")
    return df

def build_provider_summary(df):
    """Top providers by total Medicare payments"""
    print("🏥 Building provider_summary table...")

    provider_summary = df.groupby([
        "provider_npi",
        "provider_last_name",
        "provider_first_name",
        "provider_type",
        "provider_city",
        "provider_state"
    ]).agg(
        total_services        = ("total_services", "sum"),
        total_beneficiaries   = ("total_beneficiaries", "sum"),
        total_medicare_payment= ("avg_medicare_payment", "sum"),
        total_submitted_charge= ("avg_submitted_charge", "sum"),
        avg_payment_rate      = ("medicare_payment_rate", "mean"),
        avg_payment_gap       = ("payment_gap", "mean"),
        unique_procedures     = ("hcpcs_code", "nunique")
    ).reset_index()

    provider_summary["avg_payment_rate"] = provider_summary["avg_payment_rate"].round(2)
    provider_summary["avg_payment_gap"]  = provider_summary["avg_payment_gap"].round(2)
    provider_summary = provider_summary.sort_values("total_medicare_payment", ascending=False)

    path = f"{GOLD_PATH}provider_summary.csv"
    provider_summary.to_csv(path, index=False)
    print(f"✅ provider_summary saved — {len(provider_summary):,} providers\n")
    return provider_summary

def build_procedure_analytics(df):
    """Most common and costly procedures"""
    print("💊 Building procedure_analytics table...")

    procedure_analytics = df.groupby([
        "hcpcs_code",
        "hcpcs_description",
        "drug_indicator",
        "place_of_service"
    ]).agg(
        total_services        = ("total_services", "sum"),
        total_beneficiaries   = ("total_beneficiaries", "sum"),
        avg_submitted_charge  = ("avg_submitted_charge", "mean"),
        avg_medicare_payment  = ("avg_medicare_payment", "mean"),
        avg_payment_rate      = ("medicare_payment_rate", "mean"),
        provider_count        = ("provider_npi", "nunique")
    ).reset_index()

    procedure_analytics["avg_submitted_charge"] = procedure_analytics["avg_submitted_charge"].round(2)
    procedure_analytics["avg_medicare_payment"] = procedure_analytics["avg_medicare_payment"].round(2)
    procedure_analytics["avg_payment_rate"]     = procedure_analytics["avg_payment_rate"].round(2)
    procedure_analytics = procedure_analytics.sort_values("total_services", ascending=False)

    path = f"{GOLD_PATH}procedure_analytics.csv"
    procedure_analytics.to_csv(path, index=False)
    print(f"✅ procedure_analytics saved — {len(procedure_analytics):,} procedures\n")
    return procedure_analytics

def build_state_kpis(df):
    """State level KPIs"""
    print("🗺️ Building state_kpis table...")

    state_kpis = df.groupby("provider_state").agg(
        total_providers       = ("provider_npi", "nunique"),
        total_services        = ("total_services", "sum"),
        total_beneficiaries   = ("total_beneficiaries", "sum"),
        avg_submitted_charge  = ("avg_submitted_charge", "mean"),
        avg_medicare_payment  = ("avg_medicare_payment", "mean"),
        avg_payment_rate      = ("medicare_payment_rate", "mean"),
        avg_payment_gap       = ("payment_gap", "mean"),
        total_procedures      = ("hcpcs_code", "nunique")
    ).reset_index()

    state_kpis["avg_submitted_charge"] = state_kpis["avg_submitted_charge"].round(2)
    state_kpis["avg_medicare_payment"] = state_kpis["avg_medicare_payment"].round(2)
    state_kpis["avg_payment_rate"]     = state_kpis["avg_payment_rate"].round(2)
    state_kpis["avg_payment_gap"]      = state_kpis["avg_payment_gap"].round(2)
    state_kpis = state_kpis.sort_values("total_services", ascending=False)

    path = f"{GOLD_PATH}state_kpis.csv"
    state_kpis.to_csv(path, index=False)
    print(f"✅ state_kpis saved — {len(state_kpis):,} states\n")
    return state_kpis

def build_payment_analysis(df):
    """Payment analysis by provider type"""
    print("💰 Building payment_analysis table...")

    payment_analysis = df.groupby([
        "provider_type",
        "provider_state"
    ]).agg(
        total_providers       = ("provider_npi", "nunique"),
        total_services        = ("total_services", "sum"),
        avg_submitted_charge  = ("avg_submitted_charge", "mean"),
        avg_medicare_payment  = ("avg_medicare_payment", "mean"),
        avg_allowed_amount    = ("avg_medicare_allowed_amt", "mean"),
        avg_payment_rate      = ("medicare_payment_rate", "mean"),
        avg_payment_gap       = ("payment_gap", "mean")
    ).reset_index()

    payment_analysis["avg_submitted_charge"] = payment_analysis["avg_submitted_charge"].round(2)
    payment_analysis["avg_medicare_payment"] = payment_analysis["avg_medicare_payment"].round(2)
    payment_analysis["avg_allowed_amount"]   = payment_analysis["avg_allowed_amount"].round(2)
    payment_analysis["avg_payment_rate"]     = payment_analysis["avg_payment_rate"].round(2)
    payment_analysis["avg_payment_gap"]      = payment_analysis["avg_payment_gap"].round(2)
    payment_analysis = payment_analysis.sort_values("avg_payment_gap", ascending=False)

    path = f"{GOLD_PATH}payment_analysis.csv"
    payment_analysis.to_csv(path, index=False)
    print(f"✅ payment_analysis saved — {len(payment_analysis):,} rows\n")
    return payment_analysis

def build_gold():
    """Main function to build all gold tables"""
    logger.info("Starting Gold layer build")
    print("=" * 50)
    print("🥇 BUILDING GOLD LAYER")
    print("=" * 50 + "\n")

    # Load silver
    df = load_silver()

    # Build all 4 tables
    build_provider_summary(df)
    build_procedure_analytics(df)
    build_state_kpis(df)
    build_payment_analysis(df)

    print("=" * 50)
    print("🎉 Gold layer complete!")
    print("=" * 50)
    print(f"\nGold tables saved in: {GOLD_PATH}")
    print("  ✅ provider_summary.csv")
    print("  ✅ procedure_analytics.csv")
    print("  ✅ state_kpis.csv")
    print("  ✅ payment_analysis.csv")
    logger.info("Gold layer build complete!")

if __name__ == "__main__":
    build_gold()