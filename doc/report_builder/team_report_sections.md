<!--
================================================================================
CS414 FINAL REPORT — STUDENT-AUTHORED NARRATIVE FILE
================================================================================
IMPORTANT RULE (Section 5 of CS414_Semester_Project_Guidelines.md):
  "Not allowed: Submitting AI-written report text as your own"

HOW TO FINALIZE YOUR TEAM'S REPORT IN 3 EASY STEPS:
  1. Assign each of the 6 sections below to your 5–7 team members.
  2. Replace each `[STUDENT AUTHORING BLOCK ...]` placeholder with 1–3 paragraphs
     written IN YOUR OWN WORDS, weaving in the verified numbers & limitations
     listed right under each heading, and fill in your real names in TEAM_ROSTER.
  3. Run:
       ../.venv/bin/python doc/report_builder/compile_report_pdf.py
     Once zero `[STUDENT AUTHORING BLOCK` tags remain, the compiler automatically
     verifies the 8–10 page main-body rule and writes:
       public-health-environment/report.pdf
================================================================================
-->

## SECTION: TEAM_ROSTER
- Member 1 | Abdelrahman Ayman | Research Question, Batch API Caching (`fetch_data.py`), Provenance & `README.md` (Report Section 1)
- Member 2 | Hatem Aiman | Pre/Post Data Audit Functions, World Bank Aggregate Filtering & Country Harmonization Merge (Report Section 2)
- Member 3 | Karim Hammad | WHO Regex Header/String Cleaning, Dtype/Date Parsing & Domain vs. `1.5*IQR` Outlier Rules (Report Section 3)
- Member 4 | Momen Alaa | `missingno` MAR Diagnosis, `15%` Holdout Benchmark (`SimpleImputer` vs. Scaled `KNNImputer`) & `scipy.stats` Tests (Report Sections 4 & 5A)
- Member 5 | Yousef Sharaf | Matplotlib/Seaborn Visualizations (Charts 1–5), Subgroup Ethics Audit & Live Notebook Demo (Report Sections 5B & 6)

## SECTION: 1_PROBLEM_AND_QUESTION
[STUDENT AUTHORING BLOCK — Abdelrahman Ayman: Replace this block with 2 short paragraphs in your own words (~180–220 words).
Facts to include in your own prose:
- Real-world motivation: why population longevity depends simultaneously on ambient environmental risk (PM2.5 air pollution, rapid urbanization) and national healthcare infrastructure (government health expenditure %, inpatient hospital bed capacity).
- Exact testable research question & scope: 183 sovereign countries across 16 years (2000–2015, n = 2,928 country-years).
- State formal hypotheses tested in our notebook: Hypothesis 1 (H0: rho = 0 vs. H1: higher PM2.5 is negatively associated with life expectancy) and Hypothesis 2 (H0: no difference/association vs. H1: higher healthcare spending and hospital bed capacity positively relate to life expectancy and buffer high-PM2.5 populations).]

## SECTION: 2_DATA_AND_INTEGRATION
[STUDENT AUTHORING BLOCK — Hatem Aiman: Replace this block with 2–3 paragraphs in your own words (~220–260 words).
Facts to include in your own prose:
- Why two distinct raw sources were integrated (satisfying Section 2): Source A = WHO Life Expectancy CSV (2,938 raw rows x 22 cols, WHO GHO & UN Open Data); Source B = World Bank Open Data REST API v2 (4,256 JSON records per indicator for EN.ATM.PM25.MC.M3, SP.URB.TOTL.IN.ZS, SH.MED.BEDS.ZS, plus 296 /v2/country metadata entries under CC BY 4.0).
- Batch caching design: 1 batch request per indicator (date=2000:2015&per_page=20000, never per-row) saved untouched to data/raw/ so offline re-runs use local cache.
- Country-name harmonization & 1-to-1 merge: removing 79 World Bank regional/income aggregates (region_id == "NA") left 217 sovereign territories; naive merging lost 416 rows (26 countries = 14.21%, including Egypt, USA, UK, Turkey, Iran, South Korea), whereas two-stage Unicode/regex + explicit geopolitical mapping achieved 2,928 / 2,928 (100.0%) one-to-one coverage.]

## SECTION: 3_CLEANING_PIPELINE
[STUDENT AUTHORING BLOCK — Karim Hammad: Replace this block with 2 paragraphs in your own words (~200–240 words).
Facts to include in your own prose:
- Never edited raw files in data/raw/ (verified via SHA-256 hashes).
- Regex & types: converted 8 whitespace-broken WHO headers ('Life expectancy ', ' BMI ', ' thinness  1-19 years') into clean snake_case (0 defects remaining), cast string API years to int64, built record_date (datetime64), verified 0 duplicate rows, and logged/dropped 10 single-year (2013) microstate rows missing target life_expectancy (2,938 -> 2,928 rows).
- Principled domain outlier rules vs. blind 1.5*IQR deletion: explain why blind 1.5*IQR failed (flagged 10 real HIV/conflict mortality crises around 36.3 yrs on life_expectancy while flagging 0 rows on bmi despite impossible BMI = 1.0), so we converted impossible unit/sentinel errors to NaN instead of deleting countries (13 infant_deaths > 1000, 16 under_five_deaths > 1000, 629 bmi outside [10, 60], 130 income_composition == 0.0, 26 schooling == 0.0).]

## SECTION: 4_MISSINGNESS_AND_IMPUTATION
[STUDENT AUTHORING BLOCK — Momen Alaa: Replace this block with 2–3 paragraphs in your own words (~220–260 words).
Facts to include in your own prose:
- MAR diagnosis (Figure 1): missingness is structured MAR, not random MCAR — 181 / 226 (80.1%) missing total_expenditure values occur in 2015 (98.91% missing due to WHO reporting lag), 45 occur in North Korea (16/16), Somalia (16/16), and South Sudan (13/16), and Low-Income nations suffer 16.50% missing expenditure and 68.00% missing hospital beds (vs. 6.25% and 10.20% in High-Income). Explain why Listwise Deletion is rejected (drops 71.9% of rows, keeping 823/2,928, -22.23% variance shift).
- 15% Masked Holdout Benchmark (n = 405, seed = 42, Table 3 & Figure 2): Scaled KNNImputer (StandardScaler + k=5, distance-weighted) achieved MAE = 0.8342 (% pts) and RMSE = 1.3687 — a 54.2% error reduction over SimpleImputer(median) (MAE = 1.8212, variance shift -7.68%, artificial density spike at 5.75% that forces Egypt, Sweden, and USA to 5.75% in 2015). Explain why StandardScaler is essential (Unscaled KNNImputer degraded to MAE = 2.0465 because population 10^9 dominated Euclidean distance).]

## SECTION: 5_STATISTICS_AND_VISUAL_FINDINGS
[STUDENT AUTHORING BLOCK — Momen Alaa & Yousef Sharaf: Replace this block with 3–4 paragraphs in your own words (~300–360 words).
CRITICAL SECTION 9 CHECKLIST RULE — Every single finding you write MUST include an exact number AND an explicit limitation:
- Normality justification: Shapiro-Wilk rejected Gaussian normality across all 9 variables (p < 1e-10; e.g., GDP skew +3.46, PM2.5 skew +1.59), justifying Spearman rho, Kruskal-Wallis H, and Mann-Whitney U alongside Pearson r, plus checking n = 183 independent 16-year country averages to avoid repeated-measures inflation.
- Finding 1 (PM2.5 Air Pollution — Charts 1 & 2): Country-mean Spearman rho = -0.403 (p = 1.56e-8); median life expectancy drops by 11.55 years from Low PM2.5 (<15 ug/m3, 75.40 yrs) to High PM2.5 (>35 ug/m3, 63.85 yrs; Kruskal-Wallis H = 462.67, p = 3.40e-101, epsilon^2 = 0.158). Limitation: national population-weighted PM2.5 averages mask severe neighborhood/industrial exposure inequalities inside countries.
- Finding 2 (Healthcare Spending & Hospital Beds — Chart 3): Country-mean Spearman rho = +0.372 (p = 2.18e-7) for total_expenditure and rho = +0.625 (p = 3.07e-21) for hospital_beds_per_1000. Limitation: imputing 35.21% missing hospital beds shifted full-panel rho from +0.409 (n = 1,897 observed-only) to +0.577 (imputed), requiring transparent sensitivity bounds.
- Finding 3 (Healthcare Buffering in Polluted Countries — Chart 4): Inside high-PM2.5 observations (>= 21.79 ug/m3, n = 1,464), Strong Healthcare Capacity nations achieve +8.30 extra median years of life expectancy over Weak Capacity nations (72.50 vs. 64.20 yrs; Mann-Whitney U = 342,570.0, p = 7.04e-36; +5.50 yrs on expenditure >= 5.78% alone, p = 9.90e-10). Limitation: observational cross-country correlation does not prove causation due to confounding by schooling (rho = +0.847) and income composition (rho = +0.916).
- Finding 4 (Urbanization & 16-Year Inequality Trends — Charts 1 & 5): Urbanization correlates positively with longevity (country-mean rho = +0.694, p = 1.13e-27), and from 2000–2015 PM2.5 declined steadily in High-Income countries while remaining >30 ug/m3 in Low/Lower-Middle Income nations. Limitation: urbanization acts as a macro proxy for sanitation and clinic proximity rather than proving city density directly extends life.]

## SECTION: 6_ETHICS_AND_CONCLUSION
[STUDENT AUTHORING BLOCK — Yousef Sharaf: Replace this block with 2–3 paragraphs in your own words (~220–260 words).
CRITICAL SECTION 3.5 & SECTION 9 RULE — Explicitly name exact column names, exact affected groups, and our own pipeline decisions:
- 1. Microstate Exclusion: dropping 10 single-year (2013) rows missing `life_expectancy` + World Bank inner join excluded Small-Island Developing States & European microstates (`Cook Islands`, `Niue`, `Nauru`, `Tuvalu`, `Marshall Islands`, `Palau`, `Dominica`, `Saint Kitts and Nevis`, `Monaco`, `San Marino`), omitting climate-vulnerable Pacific islands.
- 2. Asymmetric Reporting & KNN Imputation Bias: `Low income` countries had 68.0% of `hospital_beds_per_1000` and 16.5% of `total_expenditure` imputed (and 100% of `Somalia` and `Democratic People's Republic of Korea` health spending synthesized from peacetime peers); explain how Scaled KNN preserved the 0.74 Low-Income bed median (vs. 2.84 global median), yet still amplified bed correlation (+0.409 -> +0.577).
- 3. Domain-Cleaning Bias on `bmi`: recoding `bmi > 60` to NaN masked 36.1% of `High income` rows (vs. 13.9% in `Lower middle income`) because raw Kaggle WHO `bmi` mixed % overweight adults with mean BMI.
- 4. Privacy, Consent & Ecological Fallacy: national aggregates protect individual identity, but citizens cannot opt out of satellite `pm25_ug_m3` / census surveillance, and policy-makers reading national `hospital_beds_per_1000` averages risk ignoring rural/peri-urban communities where pollution is high and local hospital beds are scarce.
- End with a brief 3-sentence conclusion summarizing the answer to the research question.]
