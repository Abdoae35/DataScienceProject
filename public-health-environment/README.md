# CS414 Semester Project — Track 8: Public Health, Hospital Capacity & Environment

## 1. Project Description
An end-to-end data science investigation examining how **healthcare investment and hospital capacity** (`Total expenditure`, `Hospital beds per 1,000 people`), **urbanization** (`Urban population %`), and **ambient air pollution** (`PM2.5` exposure in `µg/m³`) relate to national **Life Expectancy** across ~193 countries from **2000 to 2015**.

## 2. Data Sources & Licences (Provenance)

| Source | Dataset / Indicator | Origin Link | Licence |
|---|---|---|---|
| **Source A (CSV)** | **WHO Life Expectancy (`Life Expectancy Data.csv`)** — 2,938 country-year records (2000–2015), 22 columns | Kaggle: [Life Expectancy (WHO) by Kumar Rajarshi](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) (compiled from [WHO Global Health Observatory](https://www.who.int/data/gho) & UN open data) | Public / Academic Open Data (WHO GHO & UN Open Access Policy) |
| **Source B (REST API)** | **PM2.5 Air Pollution (`EN.ATM.PM25.MC.M3`)** — Mean annual exposure (`µg/m³`, 2000–2015) | World Bank REST API v2: `https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) |
| **Source B (REST API)** | **Urbanization (`SP.URB.TOTL.IN.ZS`)** — Urban population (`% of total`, 2000–2015) | World Bank REST API v2: `https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) |
| **Source B (REST API)** | **Hospital Beds (`SH.MED.BEDS.ZS`)** — Inpatient hospital beds (`per 1,000 people`, 2000–2015) | World Bank REST API v2: `https://api.worldbank.org/v2/country/all/indicator/SH.MED.BEDS.ZS` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) |
| **Source B (REST API)** | **World Bank Country Metadata** — ISO codes, regions & income levels (to separate sovereign nations from regional aggregates) | World Bank REST API v2: `https://api.worldbank.org/v2/country?format=json&per_page=500` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) |

## 3. Folder Structure
```text
public-health-environment/
  README.md            # Project overview, provenance links & licences, run instructions
  requirements.txt     # Python package dependencies
  fetch_data.py        # One-time batch raw data downloader (caches untouched files in data/raw/)
  notebook.ipynb       # Full reproducible data science pipeline (to be built in subsequent steps)
  data/
    raw/               # Untouched raw CSV and cached World Bank JSON payloads (never manually edited)
    processed/         # Cleaned, harmonized, merged, and imputed outputs produced by notebook.ipynb
```

## 4. How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. *(Optional if `data/raw/` is already populated)* Fetch raw datasets via batch requests:
   ```bash
   python3 fetch_data.py
   ```
3. Launch Jupyter and run all cells top-to-bottom (`Kernel -> Restart Kernel and Run All Cells`):
   ```bash
   jupyter notebook notebook.ipynb
   ```
