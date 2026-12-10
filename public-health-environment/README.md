# CS414 Semester Project — Track 8: Public Health, Hospital Capacity & Environment

**Team Members (5 Students):** Abdelrahman Ayman · Hatem Aiman · Karim Hammad · Momen Alaa · Yousef Sharaf

## 1. Project Description
An end-to-end data science investigation examining how **healthcare investment and hospital capacity** (`Total expenditure`, `Hospital beds per 1,000 people`), **urbanization** (`Urban population %`), and **ambient air pollution** (`PM2.5` exposure in `µg/m³`) relate to national **Life Expectancy** across ~193 countries from **2000 to 2015**.

## 2. Data Sources, Provenance & Licences

All raw files were retrieved programmatically on **9 December 2026** via [fetch_data.py](fetch_data.py) and stored **completely unedited** inside `data/raw/`.

| File in `data/raw/` | Source & Scope | Authoritative Origin & Catalog Link | Exact Programmatic Retrieval URL | Licence | Integrity (Size & SHA-256 Prefix) |
|---|---|---|---|---|---|
| `Life Expectancy Data.csv` | **Source A (CSV):** WHO Life Expectancy (`2,938` rows × `22` cols, `193` countries, `2000–2015`) | Compiled from [WHO Global Health Observatory (GHO)](https://www.who.int/data/gho) & [UN Data](https://data.un.org/) by Deeksha Russell & Duan Wang; published on Kaggle: [Life Expectancy (WHO) — Kumar Rajarshi](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) | `https://raw.githubusercontent.com/EvidenceN/DataSets/master/Life%20Expectancy%20Data.csv` *(keyless open mirror of the exact 2,938-row Kaggle CSV so no personal Kaggle API key is embedded)* | WHO GHO & UN Open Data Access Policy (permitted for academic & research use with attribution) | `333,442` bytes<br>`872125dd1dd0f914` |
| `wb_pm25_raw.json` | **Source B (REST API):** PM2.5 mean annual air pollution exposure (`EN.ATM.PM25.MC.M3`, `µg/m³`, `4,256` records, `2000–2015`) | World Bank Open Data (sourced from IHME Global Burden of Disease): [Catalog Page](https://data.worldbank.org/indicator/EN.ATM.PM25.MC.M3) | `https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) | `1,139,604` bytes<br>`d2bc985c32e94446` |
| `wb_urbanization_raw.json` | **Source B (REST API):** Urban population (`SP.URB.TOTL.IN.ZS`, `% of total population`, `4,256` records, `2000–2015`) | World Bank Open Data (sourced from UN World Urbanization Prospects): [Catalog Page](https://data.worldbank.org/indicator/SP.URB.TOTL.IN.ZS) | `https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) | `1,012,774` bytes<br>`9fa25066f6ea3c55` |
| `wb_hospital_beds_raw.json` | **Source B (REST API):** Inpatient hospital beds (`SH.MED.BEDS.ZS`, `per 1,000 people`, `4,256` records, `2000–2015`) | World Bank Open Data (sourced from WHO & national health ministries): [Catalog Page](https://data.worldbank.org/indicator/SH.MED.BEDS.ZS) | `https://api.worldbank.org/v2/country/all/indicator/SH.MED.BEDS.ZS?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) | `923,462` bytes<br>`98722a8a30a3eb80` |
| `wb_countries_meta.json` | **Source B (REST API Metadata):** Country ISO-3 codes, regions & income levels (`296` entries: `217` countries + `79` aggregates) | World Bank Country API Metadata: [API Docs](https://datahelpdesk.worldbank.org/knowledgebase/articles/898590-country-api-queries) | `https://api.worldbank.org/v2/country?format=json&per_page=500` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) (World Bank Open Data) | `113,954` bytes<br>`ba006d57b1fb243f` |

## 3. Folder Structure
```text
public-health-environment/
  README.md            # Project overview, provenance links & licences, run instructions
  requirements.txt     # Tested Python package versions
  fetch_data.py        # One-time batch raw data downloader (caches untouched files in data/raw/)
  notebook.ipynb       # Complete reproducible analysis (Sections 1–5: Audit, Cleaning, Merge, Imputation, Stats/Viz, Ethics)
  report.pdf           # Final 8–10 page team report + Appendices (AI-Use Log & Member Contributions) [add before zipping]
  data/
    raw/               # Untouched raw WHO CSV and cached World Bank JSON payloads (never manually edited)
    processed/         # Pipeline outputs: merged_cleaned_pre_imputation.csv & merged_cleaned_imputed.csv
```

## 4. How to Run Reproducibly (`Restart & Run All`)
1. Keep `notebook.ipynb` and `data/` in this same directory (`public-health-environment/`) so all relative `data/raw/` and `data/processed/` paths resolve automatically (in Google Colab, upload the `data/` folder into the session workspace rather than mounting Google Drive).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. *(Optional — `data/raw/` is already populated and cached locally)* To re-verify or fetch raw batch datasets:
   ```bash
   python3 fetch_data.py
   ```
4. Launch Jupyter and execute from a clean state (**Kernel → Restart Kernel and Run All Cells**):
   ```bash
   jupyter notebook notebook.ipynb
   ```
   All 30 cells run top-to-bottom offline with fixed seed `RANDOM_SEED = 42` and zero errors.
