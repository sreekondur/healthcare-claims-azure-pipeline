# 🏥 Healthcare Claims Azure Data Pipeline

![Architecture](dashboards/architecture_diagram.png)

## 📋 Overview
End-to-end data engineering pipeline processing **9.6 million real CMS Medicare records** using modern data engineering tools and cloud architecture.

## 🏗️ Architecture
```
CMS Medicare Data (9.6M rows)
        ↓
🐍 Python Ingestion (pandas + chunked processing)
        ↓
🥉 Bronze Layer (Raw Data Landing)
        ↓
🥈 Silver Layer (Cleaned + Enriched | 32 columns)
        ↓
🥇 Gold Layer (4 Analytics Tables)
        ↓
📊 Power BI Dashboard (Executive Overview)
```

## 🛠️ Tech Stack
| Category | Tools |
|----------|-------|
| **Ingestion** | Python, pandas |
| **Storage** | Azure ADLS Gen2, Local |
| **Transformation** | PySpark, pandas |
| **Orchestration** | Apache Airflow |
| **Warehouse** | Azure SQL |
| **BI** | Power BI |
| **Version Control** | Git, GitHub |

## 📊 Dataset
- **Source:** CMS Medicare Physician & Other Practitioners
- **Size:** 9,660,647 rows | 28 columns
- **Domain:** Healthcare Claims Analytics
- **Link:** [CMS Medicare Data](https://data.cms.gov/provider-summary-by-type-of-service)

## 🥇 Gold Layer Tables
| Table | Rows | Description |
|-------|------|-------------|
| `provider_summary` | 1,045,641 | Provider-level Medicare payment analytics |
| `procedure_analytics` | 7,869 | Procedure volume and cost analysis |
| `state_kpis` | 61 | State-level claims performance metrics |
| `payment_analysis` | 4,732 | Payment gap analysis by provider type |

## 📈 Key Business Insights
- **Total Providers:** 1,045,641
- **Total Services:** 1.34 Billion
- **Total Medicare Payments:** $400.5M
- **Avg Payment Rate:** 32.74%
- **Top Provider Type:** Ambulatory Surgical Center ($35M)
- **Highest Payment Gap State:** Alaska ($669 avg gap)

## 📁 Project Structure
```
healthcare-claims-azure-pipeline/
│
├── python/
│   ├── 01_ingest_bronze.py      # Raw data ingestion
│   ├── 02_transform_silver.py   # Data cleaning & enrichment
│   └── 03_build_gold.py         # Analytics table creation
│
├── bronze/                      # Raw data layer
├── silver/                      # Cleaned data layer
├── gold/                        # Analytics tables
│   ├── provider_summary.csv
│   ├── procedure_analytics.csv
│   ├── state_kpis.csv
│   └── payment_analysis.csv
│
├── dashboards/
│   ├── architecture_diagram.png
│   └── executive_overview.png
│
└── logs/                        # Pipeline logs
```

## 🚀 How to Run
1. Clone the repository
2. Install dependencies:
```bash
pip install pandas pyspark azure-storage-file-datalake azure-identity
```
3. Download CMS dataset from the link above → save as `data/cms_medicare_raw.csv`
4. Run pipeline:
```bash
python python/01_ingest_bronze.py
python python/02_transform_silver.py
python python/03_build_gold.py
```

## 👩‍💻 Author
**Sree Lakshmi Kondur**
- 4+ years experience in Data Engineering & BI
- Expertise: Azure, Databricks, Power BI, Tableau
- Domain: Healthcare & Financial Services