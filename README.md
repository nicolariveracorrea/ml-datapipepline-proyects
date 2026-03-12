# ETL Workshop - Recruitment Data Pipeline 🚀

A complete ETL pipeline for processing, analyzing, and visualizing recruitment candidate data using Google BigQuery.

## 📋 Project Description

This project implements an ETL (Extract-Transform-Load) process that:

- **Extracts** candidate data from a CSV file
- **Transforms** the data into a dimensional model (Star Schema)
- **Loads** processed data into Google BigQuery
- **Visualizes** 6 key recruitment KPIs

### Data Volume

- **50,000 candidate records**
- **10 original columns**
- **244 unique countries**
- **24 different technologies**
- **7 seniority levels**

---

## 📂 Project Structure

```
workshop 1 etl/
│
├── src/                          # Main ETL code
│   ├── main.py                   # Main execution script
│   ├── extract.py                # Data extraction module
│   ├── transform.py              # Data transformation
│   ├── load.py                   # BigQuery loading
│   ├── kpi_visualizations.py     # KPI chart generator
│   ├── extract_dw.py             # DW export utility
│   └── requirements.txt           # Python dependencies
│
├── Data/                         # Data files
│   ├── raw/
│   │   └── candidates.csv        # Original CSV (50k records)
│   └── procesos/                 # Processed data exports
│
├── notebooks/                    # Analysis and exploration
│   └── eda.ipynb                 # Jupyter EDA notebook
│
├── sql/                          # SQL queries
│   ├── create_tables.sql         # Table creation (reference)
│   └── sql_queries.sql           # Analytics queries for BI
│
├── diagrams/                     # Visual documentation
│   └── star_schema.png           # Database schema diagram
│
└── README.md                     # This file
```

---

## 🛠️ Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Cloud account with BigQuery enabled
- GCP service account credentials JSON file

---

## 📦 Installation & Setup

### 1. Navigate to project directory
```bash
cd "c:\Users\nicol\OneDrive\Desktop\workshop 1 etl"
```

### 2. Create Python virtual environment (recommended)
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies
```bash
cd src
pip install -r requirements.txt
```

**Required packages:**
- `pandas==2.0.3` - Data manipulation
- `numpy==1.24.3` - Numerical operations
- `matplotlib==3.7.2` - Static visualizations
- `seaborn==0.12.2` - Advanced plotting
- `jupyter==1.0.0` - Interactive notebooks
- `google-cloud-bigquery==3.14.0` - BigQuery client
- `google-auth==2.26.1` - GCP authentication

### 4. Configure Google Cloud credentials
Set environment variable pointing to your GCP service account JSON:
```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\service-account-key.json"
$env:GCP_PROJECT_ID="your-gcp-project-id"
```

Or add to your `.bashrc` / `.env` file for persistence.

---

## 🏃 How to Execute

### Option 1: Run Complete ETL Pipeline
```bash
cd src
python main.py
```

**Expected output:**
```
Ruta usada: C:\Users\nicol\OneDrive\Desktop\workshop 1 etl\Data\raw\candidates.csv
File loaded successfully: ...
Rows: 50000, Columns: 10

✓ Column 'Application Date' converted to datetime
✓ Country dimension created with 244 records
✓ Seniority dimension created with 7 records
✓ Technology dimension created with 24 records
✓ Date dimension created with 1646 records
✓ Business rule 'hired' applied
✓ Merges with dimensions completed
✓ Fact table created with 50000 records

Data loaded into BigQuery Data Warehouse successfully
ETL process completed successfully.
```

This script:
1. Reads `Data/raw/candidates.csv`
2. Cleans and validates data
3. Creates 4 dimensions + 1 fact table
4. Loads everything into BigQuery `recruitment_dw` dataset

### Option 2: Generate KPI Visualizations
```bash
cd src
python kpi_visualizations.py
```

**Generates 6 visualization charts:**

1. **kpi1_hires_by_technology.png** - Top 10 technologies by hires
2. **kpi2_hires_by_year.png** - Hiring trends over time
3. **kpi3_hires_by_seniority.png** - Distribution by seniority level
4. **kpi4_hires_by_country.png** - Geographic analysis (USA, Brazil, Colombia, Ecuador)
5. **kpi5_hire_rate.png** - Global hiring percentage
6. **kpi6_scores_by_technology.png** - Technical performance metrics

### Option 3: Exploratory Data Analysis
```bash
jupyter notebook notebooks/eda.ipynb
```

Opens interactive Jupyter notebook with:
- Data validation and statistics
- Distribution analysis
- Correlation studies
- Custom visualizations

---

## 📊 Project Modules

### `extract.py`
Reads CSV and performs initial validation.

```python
df = extract_data("Data/raw/candidates.csv")
```

**Functions:**
- `extract_data(file_path)` - Reads CSV with `;` separator, cleans column names

### `transform.py`
Transforms data into Star Schema dimensional model.

**Dimensions created:**
- `dim_country` - 244 unique countries
- `dim_seniority` - 7 seniority levels (Junior, Mid, Senior, Lead, Manager, Director, Executive)
- `dim_technology` - 24 technologies (Python, Java, C++, etc.)
- `dim_date` - 1,646 dates with year, month, day, quarter

**Fact Table:**
- `fact_applications` - 50,000 records

**Business Logic:**
```python
hired = (Code Challenge Score >= 7) AND (Technical Interview Score >= 7)
```

### `load.py`
Loads dimensions and fact table into BigQuery.

```python
load_data(dimensions, fact)
```

Creates `recruitment_dw` dataset and uploads tables.

### `kpi_visualizations.py`
Generates analytical charts from BigQuery queries.

---

## 📈 Key KPIs

| KPI | Description |
|-----|-------------|
| **Top Technologies** | Top 10 technologies with most hires |
| **Yearly Trends** | Hiring growth 2020-2024 |
| **Seniority Distribution** | % breakdown by experience level |
| **Geographic Analysis** | Country-specific hiring patterns |
| **Hire Rate** | Global % of successful candidates |
| **Technical Performance** | Score averages and success rates by tech stack |

---

## 🗄️ Database Schema (BigQuery)

### Logical Design (Star Schema)

```
                    dim_date
                       │
                       │
dim_country ──────┬─ fact_applications ─┬─── dim_seniority
                  │                     │
                  └─────────────────────┴─── dim_technology
```

**Visual diagram:** See `diagrams/star_schema.png`

### Dimensional Tables

**dim_country**
```sql
country_key INT64
Country STRING
```

**dim_seniority**
```sql
seniority_key INT64
Seniority STRING
```

**dim_technology**
```sql
technology_key INT64
Technology STRING
```

**dim_date**
```sql
date_key INT64
Application_Date TIMESTAMP
year INT64
month INT64
day INT64
quarter INT64
```

### Fact Table

**fact_applications (50,000 records)**
```sql
date_key INT64 (FK → dim_date)
country_key INT64 (FK → dim_country)
seniority_key INT64 (FK → dim_seniority)
technology_key INT64 (FK → dim_technology)
yoe INT64 (Years of Experience)
Code_Challenge_Score INT64 (0-10)
Technical_Interview_Score INT64 (0-10)
hired INT64 (0=No, 1=Yes)
```

---

## 🔍 Running SQL Queries

Execute analytics queries from `sql/sql_queries.sql`:

```bash
bq query --project_id=your-project-id < sql/sql_queries.sql
```

Or connect via BigQuery Console:
```
https://console.cloud.google.com/bigquery
```

---

## 📝 Jupyter Notebook

### `notebooks/eda.ipynb` 

Interactive analysis with:
- Data loading and validation
- Descriptive statistics
- Variable distributions
- Correlation analysis
- Custom visualizations

**Run:**
```bash
cd notebooks
jupyter notebook eda.ipynb
```

---

## ⚙️ Technology Stack

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.11+ | Core language |
| Pandas | 2.0.3 | Data manipulation |
| NumPy | 1.24.3 | Numerical computing |
| Google BigQuery | 3.14.0 | Cloud data warehouse |
| Google Cloud Auth | 2.26.1 | GCP authentication |
| Matplotlib | 3.7.2 | Visualizations |
| Seaborn | 0.12.2 | Statistical plots |
| Jupyter | 1.0.0 | Interactive notebooks |

---

## ✅ Project Status

### Completed ✨

- ✅ Data extraction (50,000 records)
- ✅ Star Schema transformation
- ✅ BigQuery loading
- ✅ `recruitment_dw` dataset with 5 tables
- ✅ 6 KPIs generated as PNG charts
- ✅ SQL analytics queries
- ✅ EDA Jupyter notebook
- ✅ Complete documentation

### Generated Files

```
src/
├── dw.db (legacy - keep for reference or use extract_dw.py to export from BigQuery)
├── kpi1_hires_by_technology.png       ✅ Ready
├── kpi2_hires_by_year.png             ✅ Ready
├── kpi3_hires_by_seniority.png        ✅ Ready
├── kpi4_hires_by_country.png          ✅ Ready
├── kpi5_hire_rate.png                 ✅ Ready
└── kpi6_scores_by_technology.png      ✅ Ready
```

**BigQuery Dataset:** `recruitment_dw` (Cloud-hosted)

---

## 📋 Execution Checklist

- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Set GCP credentials: `export GOOGLE_APPLICATION_CREDENTIALS=...`
- [ ] Execute ETL: `python main.py`
- [ ] Verify BigQuery: Check `recruitment_dw` dataset
- [ ] Generate KPIs: `python kpi_visualizations.py`
- [ ] Open EDA: `jupyter notebook ../notebooks/eda.ipynb`
- [ ] Review PNG charts in `src/`
- [ ] Run SQL queries: `bq query --project_id=... < ../sql/sql_queries.sql`

---

## 🐛 Troubleshooting

### ❌ Error: "ModuleNotFoundError: No module named 'google.cloud'"
```bash
pip install google-cloud-bigquery google-auth
```

### ❌ Error: "No table: fact_applications" / Dataset not found
- Ensure `python main.py` ran successfully first
- Check BigQuery dataset `recruitment_dw` exists in your GCP project

### ❌ Error: "Google credentials not found"
Set environment variables:
```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\key.json"
$env:GCP_PROJECT_ID="your-project-id"
```

### ❌ Error: Path issues on Windows
```bash
cd "c:\Users\nicol\OneDrive\Desktop\workshop 1 etl\src"
```

### ❌ Charts not generating
```bash
# Verify BigQuery dataset exists
python main.py

# Then generate charts
python kpi_visualizations.py
```

---

## 📊 Key Metrics Summary

| Metric | Value |
|--------|-------|
| Total Records Processed | 50,000 |
| Unique Countries | 244 |
| Technologies | 24 |
| Seniority Levels | 7 |
| Average Hire Rate | ~39% |
| Database Tables | 5 (4 dimensions + 1 fact) |
| KPIs Visualized | 6 charts |
| Cloud Platform | Google BigQuery |

---

## 💾 Data Export from DW

Export BigQuery tables to CSV:

```bash
python extract_dw.py
```

Creates:
```
Data/procesos/
├── dim_country.csv
├── dim_seniority.csv
├── dim_technology.csv
├── dim_date.csv
└── fact_applications.csv
```

---

## 🚀 Ready for Presentation! 🎉

All components are functional and production-ready.

**Deliverables:**
1. ✅ README.md (this documentation)
2. ✅ 6 visualization PNG charts
3. ✅ BigQuery data warehouse (`recruitment_dw`)
4. ✅ Source code (`src/`)
5. ✅ Jupyter EDA notebook
6. ✅ Star schema diagram

---

**Author:** ETL Workshop  
**Date:** February 2026  
**Platform:** Google BigQuery  
**Status:** ✨ Production Ready
