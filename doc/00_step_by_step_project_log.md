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

## Step 3 — Programmatic Cleaning, Country Harmonization, Merging & Post-Clean Audit (Completed: 10 Dec 2026)

### What We Did
1. Added **Section 2** (Cells 7–13) to [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb):
   - **Cleaned Source A (WHO CSV):** Regex-normalized all 22 headers into `snake_case` (`8` space defects $\rightarrow$ `0`), cleaned strings, cast `year` (`int64`), built `record_date` (`datetime64`), cast `status` (`category`), logged and removed `10` single-year (`2013`) microstate rows missing target `life_expectancy`, audited `1.5 * IQR` flags vs. domain bounds, and converted impossible unit/sentinel errors to `NaN` (`13` cells `infant_deaths > 1000`, `16` cells `under_five_deaths > 1000`, `629` cells `bmi` outside `[10, 60]`, `130` cells `income_composition_of_resources == 0.0`, `26` cells `schooling == 0.0`).
   - **Cleaned Source B (World Bank JSONs):** Removed `79` non-country regional/income aggregates (`region_id == "NA"`), cast `date` (`str`) $\rightarrow$ `year` (`int64`), asserted physical bounds, and merged `pm25_ug_m3`, `urbanization_pct`, `hospital_beds_per_1000`, `wb_region`, and `wb_income_level` into a clean `3,472 × 8` panel across `217` sovereign countries.
   - **Harmonized Country Names & Merged 1-to-1:** Built `harmonize_who_country_name` combining Unicode NFKD accent stripping, regex prefix/parenthetical cleanup, and an explicit 22-country geopolitical lookup map — rescuing `416` rows (`26` countries) that fail a naive join and achieving **100.0% match coverage (`2,928 / 2,928` rows)** via `pd.merge(..., validate="one_to_one")`.
   - **Generated Before-vs-After Data Audit Tables & Checkpoint:** Rendered **Table 2A** (5-stage Before vs. After dataset comparison) and **Table 2B** (30-column merged dataset audit), and saved [merged_cleaned_pre_imputation.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/processed/merged_cleaned_pre_imputation.csv).
2. Documented every cell, regex, outlier decision, and TA oral Q&A in [04_code_explained_step3_cleaning_and_merging.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/04_code_explained_step3_cleaning_and_merging.md).

### How We Verified Step 3
- Executed all 13 cells of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) top-to-bottom from a fresh Jupyter kernel (`jupyter nbconvert --to notebook --execute --inplace`) with exit code `0`, `0` unmatched countries, `0` header defects, `0` duplicate keys, and verified the integrated `Egypt (2014)` row across both sources.

---

## Step 4 — Missing-Value Visualization, Imputation Benchmark & Before/After Distribution Plot (Completed: 10 Dec 2026)

### What We Did
1. Added **Section 3** (Cells 14–18) to [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb):
   - **Visualized & Diagnosed Missingness (`missingno`):** Rendered a 2-panel `missingno.bar` + `missingno.matrix` figure sorted by `(year, wb_income_level)` and proved missingness is structured **MAR** (not MCAR): `181 / 226` (`80.1%`) of missing `total_expenditure` values occur in `year == 2015` (`98.91%` missing in 2015), `45 / 226` occur in conflict/isolated nations (`North Korea 16/16`, `Somalia 16/16`, `South Sudan 13/16`), and `Low income` countries face `16.50%` missing `total_expenditure` (vs. `6.25%` in `High income`) and `68.00%` missing `hospital_beds_per_1000` (vs. `10.20%` in `High income`).
   - **Compared 5 Strategies on `total_expenditure` + `15%` Masked Holdout Validation (`n = 405`, `RANDOM_SEED = 42`):**
     - `Listwise Deletion (all columns)`: retains only `823 / 2,928` rows (`28.1%`) and shrinks variance by `-22.23%`.
     - `SimpleImputer(mean)`: `MAE = 1.8223`, `RMSE = 2.3420`, variance shift `-7.72%`.
     - `SimpleImputer(median)`: `MAE = 1.8212`, `RMSE = 2.3509`, variance shift `-7.68%` (forces Egypt, Sweden, and USA to `5.75%` in `2015`).
     - `Unscaled KNNImputer(k=5)`: `MAE = 2.0465`, `RMSE = 2.7071` (proves raw `population`/`gdp` scales distort Euclidean neighbor matching without `StandardScaler`).
     - **`Scaled KNNImputer(StandardScaler + k=5, weights="distance")` (Selected Winner):** **`MAE = 0.8342` (`54.2%` error reduction vs. `SimpleImputer`)**, **`RMSE = 1.3687`**, and minimal variance shift (**`-2.67%`**).
   - **Rendered Before-vs-After Distribution Plot & Exported Final Dataset:** Generated a 2-panel KDE density overlay + comparative boxplot figure with explicit `% of Total Government Expenditure` units, added `total_expenditure_was_imputed` and `hospital_beds_was_imputed` audit flags for Step 6 Ethics, verified `0` remaining numeric `NaN`s, and exported [merged_cleaned_imputed.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/processed/merged_cleaned_imputed.csv) (`2,928` rows × `32` columns).
2. Documented every cell, formula, validation test, and TA oral Q&A in [05_code_explained_step4_missing_values_and_imputation.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/05_code_explained_step4_missing_values_and_imputation.md).

### How We Verified Step 4
- Executed all 18 cells of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) top-to-bottom from a fresh Jupyter kernel (`nbconvert --execute`) with exit code `0`, verified both embedded PNG figures rendered cleanly, and confirmed `merged_cleaned_imputed.csv` has shape `(2,928, 32)` with `0` `NaN` values.

---

## Step 5 — Exploratory Data Analysis, `scipy.stats` Inference & 5 Honest Visualizations (Completed: 10 Dec 2026)

### What We Did
1. Added **Section 4** (Cells 19–27) to [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb):
   - **Descriptive & Normality Audit (`Table 4A`):** Reported `Mean`, `SD`, `Median`, `IQR`, `Min`, `Max`, `Skewness`, and Shapiro-Wilk normality $p$-values across 9 key features (`n = 2,928`), justifying non-parametric rank methods alongside parametric metrics.
   - **Multi-Level Correlations & Imputation Sensitivity (`Table 4B`):** Tested drivers against `life_expectancy` across the full panel (`n = 2,928`), independent 16-year country averages (`n = 183`), and pre-imputation observed rows (`PM2.5` $\rho_{\text{country}} = -0.403, p = 1.56 \times 10^{-8}$; `Hospital beds` $\rho_{\text{country}} = +0.625, p = 3.07 \times 10^{-21}$ [observed-only $\rho = +0.409$]; `Healthcare expenditure` $\rho_{\text{country}} = +0.372, p = 2.18 \times 10^{-7}$ [observed-only $\rho = +0.294$]; `Urbanization` $\rho_{\text{country}} = +0.694, p = 1.13 \times 10^{-27}$).
   - **Group Hypothesis Tests (`scipy.stats.kruskal` & `mannwhitneyu`):**
     - *Test 1 (`kruskal`):* `11.55`-year median `life_expectancy` drop from `Low PM2.5 (<15 µg/m³)` (`75.40` yrs) to `High PM2.5 (>35 µg/m³)` (`63.85` yrs), `H = 462.67, p = 3.40e-101, epsilon^2 = 0.158`.
     - *Test 2 (`mannwhitneyu` Healthcare Buffering):* Inside high-`PM2.5` settings (`>= 21.79 µg/m³`, `n = 1,464`), **Strong Healthcare Capacity** countries achieve **`+8.30` extra median years** (`72.50` vs. `64.20` yrs, `U = 342,570.0, p = 7.04e-36`; and **`+5.50` years** using `total_expenditure >= 5.78%` alone, `p = 9.90e-10`).
   - **Plain-Language Findings & 5 Publication-Grade Charts (Exceeding 4-Chart Minimum):** Paired every finding with an exact quantitative number + methodological limitation, and rendered **Charts 1–5** with explicit axis units, sample sizes `n`, and colorblind-safe Okabe-Ito / teal-rose palettes.
2. Documented every statistical test, chart design decision, and TA oral Q&A in [06_code_explained_step5_statistics_and_visualizations.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/06_code_explained_step5_statistics_and_visualizations.md).

### How We Verified Step 5
- Executed all 27 cells of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) top-to-bottom from a fresh Jupyter kernel (`nbconvert --execute`) in `17s` with exit code `0`, confirming all statistical tables and all 5 embedded PNG visualizations rendered cleanly without warnings or errors.

---

## Step 6 — Dataset-Specific Ethics Audit, Clean-Room Verification & Submission Blueprint (Completed: 10 Dec 2026)

### What We Did
1. Added **Section 5 (Ethics & Pipeline-Induced Bias Audit)** and **Section 6 (Conclusion)** (Cells 28–30) to [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb):
   - **Table 5A (Subgroup Imputation & Recoding Audit):** Quantified exact imputation rates across World Bank income groups (`68.0%` of `Low income` `hospital_beds_per_1000` imputed vs. `10.2%` in `High income`), proved `Scaled KNNImputer` preserved the `Low income` bed median (`0.74` vs. `0.74` observed, avoiding the `3.8x` distortion to `2.84` under `SimpleImputer`), and revealed that our `bmi > 60` cleaning threshold masked `36.1%` of `High income` rows due to WHO/Kaggle overweight-prevalence mislabelling.
   - **Table 5B (Fragile & Conflict States Audit):** Highlighted `Democratic People's Republic of Korea` (`16/16` yrs imputed, mean `5.84%`), `Somalia` (`16/16` yrs, mean `4.61%`), and `South Sudan` (`13/16` yrs, mean `4.43%`).
   - **Structured 4-Pillar Ethics Matrix:** Explicitly named **exact columns**, **affected groups** (including the `10` excluded SIDS/European microstates and rural/peri-urban communities), and **pipeline decisions** alongside privacy, consent, and ecological-fallacy risks.
2. Updated [README.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/README.md) with complete folder inventory and clean-kernel run instructions.
3. Added [07_code_explained_step6_ethics_audit.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/07_code_explained_step6_ethics_audit.md) and [08_report_presentation_and_oral_defense_blueprint.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/08_report_presentation_and_oral_defense_blueprint.md) (8–10 page student report blueprint, 12-minute live presentation + demo timing plan, and 15-mark TA oral defense sheet).

### How We Verified Step 6 (Full 22-Point Hygiene Pass)
- Executed all 30 cells (`18` code cells, `12` markdown cells) of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) top-to-bottom from a fresh Jupyter kernel (`nbconvert --execute`) in `24s` with `0` errors and `7` embedded PNG figures.
- Cryptographically verified all 5 files in `data/raw/` match their original Step 1 SHA-256 checksums (`100%` untouched), confirmed `0` hardcoded OS paths, `0` Google Drive mounts, `0` API keys, and verified `# AI-assisted` disclosure comments on every code cell.

---

## Complete AI-Use Log (Ready for Final Report Appendix A)

> Per Section 5 of the guidelines, paste or adapt this complete disclosure table directly into **Appendix A (AI-Use Log)** of your team's 8–10 page `report.pdf`.

| Step / Date | AI Tool Used | Task Requested | What We Checked / Modified | How We Verified It |
|---|---|---|---|---|
| Step 1 (9 Dec 2026) | Antigravity AI Assistant | Write a batch Python script (`fetch_data.py`) to download and locally cache the WHO Life Expectancy CSV and World Bank REST API v2 indicators (`EN.ATM.PM25.MC.M3`, `SP.URB.TOTL.IN.ZS`, `SH.MED.BEDS.ZS`, and country metadata) for 2000–2015 without per-row API calls or hardcoded absolute paths. | Verified relative `Path(__file__).resolve().parent / "data" / "raw"` paths, ensured `# AI-assisted` header comment is present, and added payload validation (`has_valid_wb_records`) to confirm non-null indicator values before saving. | Ran `fetch_data.py` once online to populate `data/raw/`, audited row counts (`2,938` CSV rows; `4,256` JSON records per indicator), and re-ran offline to confirm `[CACHE HIT]` behavior with zero network calls. |
| Step 2 (9 Dec 2026) | Antigravity AI Assistant | Structure Section 1 of `notebook.ipynb`: offline-first JSON-to-DataFrame loader and reusable pre-cleaning data-audit functions (`summarize_datasets_audit`, `build_column_audit_table`). | Verified `# AI-assisted` comments on code cells, confirmed raw types/nulls/aggregates were kept uncleaned for an honest baseline audit, and used `repr(col)` so trailing/double whitespace defects in WHO headers are explicitly visible. | Executed `notebook.ipynb` from a clean Jupyter kernel (`nbconvert --execute`) and verified counts (`2,938 × 22` WHO rows, `8` header space defects, `2,563` missing WHO cells, `79` WB aggregates, `30` unmatched country names). |
| Step 3 (10 Dec 2026) | Antigravity AI Assistant | Build Section 2 programmatic cleaning pipeline (regex header/string standardization, dtype/date casting, `1.5*IQR` vs. domain outlier cleaning, World Bank aggregate filtering, two-stage country-name harmonization, and `one_to_one` merge). | Replaced blind `1.5*IQR` row deletion with targeted domain-bound `NaN` recoding (`infant_deaths > 1000`, `bmi` outside `[10, 60]`, `0.0` HDI/schooling sentinels) after seeing `1.5*IQR` missed `BMI = 1.0` while flagging real HIV-crisis life expectancy rows; verified all 26 full-panel country mappings. | Ran full clean-kernel execution (`nbconvert --execute`), verified `2,928 / 2,928` (`100.0%`) harmonized row match (`vs. 416 rows lost naively`), `validate="one_to_one"` success, and inspected Before-vs-After Audit Tables 2A & 2B. |
| Step 4 (10 Dec 2026) | Antigravity AI Assistant | Build Section 3 missingness visualization (`missingno`), MAR stratification audit, 5-strategy imputation benchmark (`Listwise Deletion`, `SimpleImputer` mean/median, `Unscaled KNNImputer`, `Scaled KNNImputer`) with `15%` holdout validation (`seed=42`), and Before-vs-After KDE/boxplot figure. | Added `StandardScaler` + inverse transform around `KNNImputer` and included `Unscaled KNNImputer` as a control after verifying unscaled `population`/`gdp` degraded MAE (`2.0465` unscaled vs. `0.8342` scaled); preserved `*_was_imputed` flags for ethics auditing. | Executed full notebook from clean kernel (`nbconvert --execute`), inspected `2015` country sanity checks (`Egypt`, `Sweden`, `USA`), verified KDE/boxplot charts, and confirmed `merged_cleaned_imputed.csv` has `0` missing values. |
| Step 5 (10 Dec 2026) | Antigravity AI Assistant | Build Section 4 descriptive summary, `scipy.stats` tests (`shapiro`, `pearsonr`, `spearmanr`, `kruskal`, `mannwhitneyu`), and 5 Matplotlib/Seaborn visualizations answering the research question. | Added `n = 183` country-average correlations (eliminating 16-year repeated-measures inflation) and pre-imputation observed-only sensitivity checks (`hospital_beds` $\rho = +0.409$ observed vs. $+0.577$ imputed); verified explicit units on every chart axis. | Ran clean-kernel notebook execution (`nbconvert --execute`), verified all test statistics against standalone `scipy.stats` validation, and checked all 5 rendered PNG figures. |
| Step 6 (10 Dec 2026) | Antigravity AI Assistant | Build Section 5 programmatic subgroup ethics audit (`Table 5A` & `Table 5B`) comparing pre- vs. post-imputation medians across income tiers and conflict states, and perform automated pre-submission reproducibility audit. | Used `*_was_imputed` flags to expose `36.1%` High-Income `bmi > 60` recoding bias and `100%` synthesized healthcare expenditure in `Somalia` and `North Korea`; ensured all report prose remains 100% student-authored per Section 5 policy. | Executed all 30 cells from a fresh Jupyter kernel (`0` errors), verified SHA-256 integrity of `data/raw/`, and checked `0` absolute paths or API keys. |

---

## Remaining Human-Only Tasks for Your Team (Before Zipping & Submitting From 12 Dec 2026)
1. **Write `report.pdf` (8–10 pages + Appendices A & B)** in your team's own words following [08_report_presentation_and_oral_defense_blueprint.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/08_report_presentation_and_oral_defense_blueprint.md), export it as `report.pdf`, and place it inside `public-health-environment/report.pdf`.
2. **Compress `public-health-environment/` into a single `.zip` file** for submission.
3. **Rehearse the 12-minute presentation + 2-minute live notebook demo** and review `doc/01_...` through `doc/08_...` so every member aces the **15-mark TA oral Q&A** — and submit each student's **confidential peer evaluation**.
- **Step 5:** Descriptive Statistics, `scipy.stats` Correlations & Hypothesis Tests, and 4+ Publication-Grade Seaborn/Matplotlib Charts (`doc/06_...`).
- **Step 6:** Dataset- & Pipeline-Specific Ethics Audit (naming exact columns, groups, and decisions), Clean-Room `Restart & Run All` Check, and Report Outline (`doc/07_...`).
