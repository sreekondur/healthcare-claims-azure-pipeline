# 🏥 Healthcare Claims Azure Data Pipeline

## Overview
End-to-End data engineering pipeline processing real CMS medicare claims datausing Azure cloud services and modern data engineering tools.

## 🏗️ Architecture
Raw CMS Data → Python Ingestion → ADLS Gen2 (Bronze) → PySpark Transforms (Silver) → Azure SQL (Gold) → Power BI Dashboard

## 🛠️ Tech Stack
- **Orchestration:** Apache Airflow
- **Ingestion:** Python, Azure CLI
- **Storage:** Azure Data Lake Storage Gen2
- **Transformation:** PySpark / Databricks
- **Warehouse:** Azure SQL
- **BI:** Power BI, Tableau

## 📊 Dataset
CMS Medicare Physician & Other Practitioners dataset - 2M+ real healthcare records

## 📁 Project Structure
- `/data` - Raw CMS dataset
- `/python` - Ingestion scripts
- `/pipelines` - Airflow DAG files
- `/notebooks` - PySpark transformation notebooks
- `/sql` - SQL scripts
- `/dashboards` - Power BI & Tableau screenshots

## 🎯 Business KPIs Tracked
- Claims denial rate by provider
- Cost per member per month
- Readmission rates by speciality
- Top procedures by volume & cost