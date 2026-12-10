# Final 22-Point Pre-Submission Checklist Audit (Section 9 of Guidelines)

This checklist maps **every single checkbox** from **Section 9 ("Before you submit", Page 4)** of [CS414_Semester_Project_Guidelines.pdf](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.pdf) to its exact proof in `public-health-environment/` and `doc/`.

---

## Box 1: DATA (5 / 5 Verified & Complete)

- [x] **Two sources or facets, actually merged in code**
  - *Proof:* Source A (`Life Expectancy Data.csv` — WHO CSV) + Source B (`wb_pm25_raw.json`, `wb_urbanization_raw.json`, `wb_hospital_beds_raw.json`, `wb_countries_meta.json` — World Bank REST API v2) merged programmatically via `pd.merge(..., on=["wb_country_name", "year"], how="inner", validate="one_to_one")` in **Cell 11** of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb).
- [x] **No pre-cleaned toy dataset**
  - *Proof:* Prohibited toy datasets (Iris, cleaned Titanic) are not used. Raw WHO CSV had `8` whitespace-corrupted headers, `2,563` missing cells, and `814` unit/sentinel errors; raw World Bank JSONs had nested records, string years, `79` non-country aggregates, and `26` full-panel country-name mismatches.
- [x] **Volume meets section 2, and any sampling is documented with a fixed seed**
  - *Proof:* Approved Track 8 explicitly approves the ~2,900-row WHO Life Expectancy dataset (`2,938` raw rows $\rightarrow$ `2,928` cleaned & merged rows across `183` sovereign countries, combined with `4,256` World Bank API records per indicator). No down-sampling was needed, and the `15%` holdout validation mask uses `RANDOM_SEED = 42`.
- [x] **Links and licences listed in the `README.md`**
  - *Proof:* Full provenance table with authoritative links, exact API query URLs, WHO/UN Open Data & World Bank `CC BY 4.0` licences, retrieval date, byte sizes, and SHA-256 hashes in [README.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/README.md#L6-L16).
- [x] **API responses saved locally; raw data unedited**
  - *Proof:* All 4 World Bank batch JSON responses are cached in `data/raw/` (`[LOCAL CACHE]` hits on re-run with zero live network calls), and all 5 files in `data/raw/` cryptographically match their original Step 1 SHA-256 checksums (`0` edits).

---

## Box 2: NOTEBOOK (7 / 7 Verified & Complete)

- [x] **Restart and run all completes with no errors**
  - *Proof:* Clean-kernel execution (`jupyter nbconvert --to notebook --execute --inplace`) completed across all `30` cells (`execution_count` `1..18`) with `0` errors and `0` warnings.
- [x] **No absolute paths, and no Google Drive mount**
  - *Proof:* Automated scan confirmed `0` occurrences of `/Users/`, `C:\`, `/content/drive`, or `drive.mount`. Every path uses `Path("data/raw")` and `Path("data/processed")`.
- [x] **Seeds set wherever anything is random**
  - *Proof:* `RANDOM_SEED = 42` is set in **Cell 2** (`random.seed(42)`, `np.random.seed(42)`) and passed explicitly to `np.random.default_rng(RANDOM_SEED)` in **Cell 16**'s `15%` holdout validation.
- [x] **Data-audit table before *and* after cleaning**
  - *Proof:* **Tables 1A & 1B** (Before Cleaning, **Cell 6**) and **Tables 2A & 2B** (Before vs. After Cleaning & Merging side-by-side, **Cell 13**).
- [x] **Two imputation methods compared, with a before/after distribution plot**
  - *Proof:* **Cell 16 (`Table 3B`)** compares 5 strategies (`Listwise Deletion`, `SimpleImputer(mean)`, `SimpleImputer(median)`, `Unscaled KNNImputer`, and `Scaled KNNImputer`) on `total_expenditure` (`226` real missing values), and **Cell 17** renders the 2-panel **Before-vs-After KDE Density Overlay & Boxplot Figure**.
- [x] **At least one correlation or test, interpreted in plain language**
  - *Proof:* **Cell 21 (`Table 4B`)** runs `scipy.stats` `shapiro`, `pearsonr`, `spearmanr` (panel, `n=183` country means, and pre-imputation sensitivity), `kruskal` (`H = 462.67, p = 3.40e-101`), and `mannwhitneyu` (`U = 342,570, p = 7.04e-36`), followed by plain-language interpretations in **Cell 22**.
- [x] **At least four charts, each with labelled axes and units**
  - *Proof:* **5 EDA charts** (**Charts 1–5** in **Cells 23–27**, plus `2` missingness/imputation figures = `7` total figures), every single axis explicitly labelled with units (`years`, `µg/m³`, `% of Govt. Expenditure`, `beds per 1,000 people`, `Spearman rho`, `Year (2000–2015)`).

---

## Box 3: REPORT (3 Content Items Ready in Blueprint; Team Writes 8–10 Page PDF)

- [ ] **8 to 10 pages** *(Team action: write `report.pdf` in your own words following the exact 8–10 page budget in [08_report_presentation_and_oral_defense_blueprint.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/08_report_presentation_and_oral_defense_blueprint.md) — remember Section 5 forbids AI-written report text!)*
- [x] **Each finding carries a number and a limitation** *(Prepared & verified in **Cell 22** of `notebook.ipynb` and Section 1 of `doc/08_...` — include both the number and limitation when writing each finding in `report.pdf`.)*
- [x] **Ethics names specific columns, groups and decisions** *(Prepared & verified in **Cells 29–30 (`Tables 5A/5B` & 4-Row Ethics Matrix)** — names exact columns `life_expectancy`, `hospital_beds_per_1000`, `total_expenditure`, `bmi`, `pm25_ug_m3`; exact groups `10` SIDS/European microstates, `Low income` & conflict states `Somalia`/`North Korea`/`South Sudan`, `High income` states; and exact pipeline decisions.)*
- [x] **AI-Use Log appendix** *(Complete 6-step disclosure table ready in [00_step_by_step_project_log.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/00_step_by_step_project_log.md) — attach as **Appendix A** of `report.pdf`.)*
- [ ] **Contribution note for every member** *(Team action: fill in each of your 5–7 members' owned tasks as **Appendix B** of `report.pdf`, matching your confidential peer evaluations.)*

---

## Box 4: SUBMISSION & PRESENTATION (2 Technical Items Complete; 3 Final Team Actions)

- [ ] **ZIP contains notebook, README, requirements and data** *(Ready in `public-health-environment/`: already contains `notebook.ipynb`, `README.md`, `requirements.txt`, `fetch_data.py`, `data/raw/`, and `data/processed/`. Drop your finished `report.pdf` into `public-health-environment/` and compress into `public-health-environment.zip`!)*
- [x] **No API keys left in the notebook** *(Verified via automated scan: `0` API keys anywhere; World Bank API is keyless and WHO CSV uses a keyless open mirror.)*
- [ ] **Peer evaluation submitted by each student** *(Individual student action on the course portal from 12 Dec 2026.)*
- [ ] **Presentation fits 12 minutes, rehearsed end to end** *(Follow the stopwatch timing script in Section 3 of [08_report_presentation_and_oral_defense_blueprint.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/08_report_presentation_and_oral_defense_blueprint.md).)*
- [ ] **Every member presents and can explain any line of the code** *(Every line of code is explained in plain English across `doc/01_...` through `doc/07_...` with practice TA "What-If" Q&A.)*
