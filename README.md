# azentrix-dataengineer-task1
Automated ETL Pipeline for Azentrix Data Engineer Internship Task
# Mini Data Lakehouse Project
## Architecture

CSV + REST API
        ↓
     RAW LAYER
        ↓
  TRANSFORMATION (ETL)
        ↓
  PROCESSED (Parquet)
        ↓
  PostgreSQL Database
        ↓
  Streamlit Dashboard

## Features
- 2 data sources (CSV + API)
- Raw + processed layers
- ETL pipeline
- PostgreSQL storage
- Streamlit dashboard with analytics
- Docker Compose setup

## Run Project
```bash
docker compose up --build

---

# 🚀 11. RUN ORDER (IMPORTANT)

Run in this order:

### 1. Start system
```bash
docker compose up -d



python pipeline/extract_api.py
python pipeline/load_csv.py
python pipeline/transform.py
python pipeline/load_db.py

http://localhost:8501