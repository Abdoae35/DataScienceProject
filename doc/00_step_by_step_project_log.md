# Chronological Step-by-Step Project Log & AI-Use Tracker

This file records **every action taken in the project from the beginning**, why it was done, and how it satisfies [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md).

---

## Step 0 — Guidelines Audit & Topic Selection (Completed: 9 Dec 2026)

### What We Did
1. Audited all 4 pages of [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md) and [CS414_Semester_Project_Guidelines.pdf](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.pdf).
2. Identified critical project rules and disqualifiers:
   - Single-CSV projects or pre-cleaned toy datasets (Iris, cleaned Titanic) are **automatically disqualified** (Section 2).
   - API queries must be requested **in batches** (never per row) and **saved locally** so re-runs do not repeat live network calls (Section 2).
   - Raw files in `data/raw/` must **never be edited manually**; all paths must be **relative** (`data/raw/...`), and random operations must use **fixed seeds** (Section 8).
   - Every student must explain any code cell orally; scoring `< 6/15` in oral understanding caps the individual project mark at `60/100` (Section 7).
   - AI-assisted code must carry `# AI-assisted` comments and be logged in an **AI-Use Log**, while final report prose must be written by the students in their own words (Section 5).
3. Selected **Approved Track 8: Public health & environment**, enriched with one hospital-infrastructure indicator (`Hospital beds per 1,000 people`) from the exact same World Bank API so the project is 100% pre-approved under Track 8 while also analyzing hospital capacity.

---

## Step 1 — Project Scaffold & Batch Raw Data Acquisition (Completed: 9 Dec 2026)

### What We Created
Created the official deliverable directory `public-health-environment/` matching Section 6 of the guidelines:
- [README.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/README.md) — Project description, exact data source links, open-data licenses, folder map, and execution steps.
- [requirements.txt](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/requirements.txt) — Python package dependencies (`pandas`, `numpy`, `scipy`, `scikit-learn`, `matplotlib`, `seaborn`, `missingno`, `requests`, `jupyter`, `ipykernel`).
- [fetch_data.py](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/fetch_data.py) — Reproducible batch download script (tagged `# AI-assisted`) using relative paths and local caching.
- `public-health-environment/data/raw/` — Populated with 5 untouched raw files:
  1. [Life Expectancy Data.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/Life%20Expectancy%20Data.csv) (`333,442` bytes | `2,938` data rows × `22` columns)
  2. [wb_countries_meta.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_countries_meta.json) (`113,954` bytes | `296` entries: `217` real countries + `79` regional/income aggregates)
  3. [wb_pm25_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_pm25_raw.json) (`1,139,604` bytes | `4,256` records, `3,968` non-null | Indicator `EN.ATM.PM25.MC.M3`)
  4. [wb_urbanization_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_urbanization_raw.json) (`1,012,774` bytes | `4,256` records, `4,240` non-null | Indicator `SP.URB.TOTL.IN.ZS`)
  5. [wb_hospital_beds_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_hospital_beds_raw.json) (`923,462` bytes | `4,256` records, `2,437` non-null | Indicator `SH.MED.BEDS.ZS`)
- `public-health-environment/data/processed/` — Created empty directory for cleaned outputs in later steps.

### How We Verified Step 1
1. **Offline Re-Run Verification:** Ran `python3 fetch_data.py` inside a network-disabled sandbox environment. All 5 files hit `[CACHE HIT]` and completed with exit code `0` and zero network requests.
2. **Raw Defect & Structure Audit (Read-Only):**
   - Confirmed `2,938` rows × `22` columns across `193` WHO countries (`2000–2015`).
   - Confirmed `8` headers have trailing/leading/double whitespace and `14` columns contain `2,563` genuine missing values (`226` missing in `Total expenditure`).
   - Confirmed `79` World Bank non-country aggregate entries (`region.id == "NA"`) and `30` WHO country names requiring programmatic harmonization before merging.

---

## Step 1.5 — Team Study & Code Documentation Setup (Completed: 9 Dec 2026)

### What We Created
Created the `doc/` workspace folder containing:
- [README.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/README.md)
- [00_step_by_step_project_log.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/00_step_by_step_project_log.md) *(this file)*
- [01_code_explained_fetch_data.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/01_code_explained_fetch_data.md)
- [02_raw_data_origins_and_how_they_connect.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/02_raw_data_origins_and_how_they_connect.md)

---

## Step 2 — Virtual Environment, Notebook Section 1 & Pre-Cleaning Audit (Completed: 9 Dec 2026)

### What We Did
1. Created `.venv` outside the submission directory (`/Users/macbookpro/Desktop/DataSciencePRoject/.venv`) and installed all required packages (`pandas 3.1.2`, `numpy 2.5.5`, `scipy 1.18.1`, `scikit-learn 1.9.1`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `missingno 0.5.2`, `requests 2.34.2`, `jupyter 1.1.1`, `ipykernel 7.4.0`), recording tested versions in [requirements.txt](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/requirements.txt).
2. Created **Section 1** of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) (Cells 1–6):
   - Stated the specific, testable research question, formal $H_0 / H_1$ hypotheses, and data provenance table.
   - Configured deterministic `RANDOM_SEED = 42` and strictly relative paths (`Path("data/raw")`, `Path("data/processed")`).
   - Built an offline-first loader (`load_or_fetch_wb_json`) and JSON flattener (`flatten_raw_wb_indicator`, `flatten_raw_wb_countries_meta`) that read directly from `data/raw/` without repeating live API calls.
   - Built reusable audit functions (`summarize_datasets_audit` and `build_column_audit_table`) and generated **Table 1A** (Dataset-Level Pre-Cleaning Overview), **Table 1B** (22-Column WHO Pre-Cleaning Audit), and **Cross-Source Integration Diagnostics** (`8` whitespace-broken headers, `2,563` missing WHO cells, `79` World Bank non-country aggregate entries, string `date` dtype, and `30` mismatched WHO country names).
3. Added complete cell-by-cell and line-by-line documentation in [03_code_explained_step2_loading_and_audit.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/03_code_explained_step2_loading_and_audit.md).

### How We Verified Step 2
- Executed `jupyter nbconvert --to notebook --execute --inplace notebook.ipynb` from a completely fresh kernel: all code cells (`execution_count` 1, 2, 3) ran top-to-bottom with exit code `0`, zero warnings/errors, and `[LOCAL CACHE]` hits on all raw JSON files.

---

## Running AI-Use Log (Ready for Final Report Appendix)

> Per Section 5 of the guidelines, keep this table updated so you can paste or adapt it directly into the **AI-Use Log Appendix** of your final report.

| Step / Date | AI Tool Used | Task Requested | What We Checked / Modified | How We Verified It |
|---|---|---|---|---|
| Step 1 (9 Dec 2026) | Antigravity AI Assistant | Write a batch Python script (`fetch_data.py`) to download and locally cache the WHO Life Expectancy CSV and World Bank REST API v2 indicators (`EN.ATM.PM25.MC.M3`, `SP.URB.TOTL.IN.ZS`, `SH.MED.BEDS.ZS`, and country metadata) for 2000–2015 without per-row API calls or hardcoded absolute paths. | Verified relative `Path(__file__).resolve().parent / "data" / "raw"` paths, ensured `# AI-assisted` header comment is present, and added payload validation (`has_valid_wb_records`) to confirm non-null indicator values before saving. | Ran `fetch_data.py` once online to populate `data/raw/`, audited row counts (`2,938` CSV rows; `4,256` JSON records per indicator), and re-ran offline to confirm `[CACHE HIT]` behavior with zero network calls. |
| Step 2 (9 Dec 2026) | Antigravity AI Assistant | Structure Section 1 of `notebook.ipynb`: offline-first JSON-to-DataFrame loader and reusable pre-cleaning data-audit functions (`summarize_datasets_audit`, `build_column_audit_table`). | Verified `# AI-assisted` comments on code cells, confirmed raw types/nulls/aggregates were kept uncleaned for an honest baseline audit, and used `repr(col)` so trailing/double whitespace defects in WHO headers are explicitly visible. | Executed `notebook.ipynb` from a clean Jupyter kernel (`nbconvert --execute`) and verified counts (`2,938 × 22` WHO rows, `8` header space defects, `2,563` missing WHO cells, `79` WB aggregates, `30` unmatched country names). |

---

## Upcoming Steps (Pending Your Approval Before Each Step)
- **Step 3:** Programmatic Cleaning of Source A (WHO CSV) & Source B (World Bank JSONs) + Country Name Harmonization + Programmatic Merge + Post-Cleaning Data Audit Table (`doc/04_...`).
- **Step 4:** Missing-Value Visualization (`missingno`) & Imputation Benchmark (`Deletion` vs `SimpleImputer` vs scaled `KNNImputer` on `Total expenditure`) + Before/After Distribution Plots (`doc/05_...`).
- **Step 5:** Descriptive Statistics, `scipy.stats` Correlations & Hypothesis Tests, and 4+ Publication-Grade Seaborn/Matplotlib Charts (`doc/06_...`).
- **Step 6:** Dataset- & Pipeline-Specific Ethics Audit (naming exact columns, groups, and decisions), Clean-Room `Restart & Run All` Check, and Report Outline (`doc/07_...`).
