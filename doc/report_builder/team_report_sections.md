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
Air pollution affects humans because it can harm them with diseases that reach the lungs, and this affects their life. In this project, we are trying to find the relation between the resources that lead to a long life, such as spending money on health care and the number of hospitals, and the life expectancy of people in each country. We studied 183 countries over 16 years (2000–2015), which gives 2,928 country-year records.

Before we started, we expected to find that countries with a low average of pollution and a large number of hospitals have a higher average life expectancy.

## SECTION: 2_DATA_AND_INTEGRATION
Our data comes from two sources: a CSV file from the World Health Organization (WHO) with 2,938 rows and 22 columns, and an API from World Bank Open Data covering PM2.5 air pollution, urbanization, and hospital beds (4,256 records per indicator) plus country metadata. We saved the World Bank API files locally inside `data/raw/` using batch requests instead of calling the API every time, because repeated calls could hit the API limit and make the notebook slow or fail offline.

Because we have two different sources and both spell some countries in different ways (for example, `"Egypt"` in WHO versus `"Egypt, Arab Rep."` in the World Bank), we needed to solve this naming problem so we could group and combine the countries cleanly after removing 79 non-country World Bank summary groups. Without fixing the country names first, we would drop 416 rows (26 countries, or 14.21% of the data). Fixing the names helped us combine both sources with 2,928 out of 2,928 rows matched (100%).

## SECTION: 3_CLEANING_PIPELINE
We kept all raw files in `data/raw/` untouched and cleaned everything in Python. First, we used regex to fix the 8 broken WHO headers (turning headers like `' BMI '` and `' thinness  1-19 years'` into clean `snake_case`), trimmed text values, converted World Bank string years into integer `year` values, created a `record_date` column, confirmed zero duplicate rows, and dropped 10 single-year (2013) microstate rows that were missing our target `life_expectancy` (2,938 to 2,928 rows).

For outliers, we did not blindly delete rows using the `1.5 * IQR` rule because it made mistakes on our data: on `life_expectancy` it flagged 10 real countries facing severe health crises (~36.3 years), while on `bmi` it flagged 0 rows even though values like `BMI = 1.0` are impossible. Instead of deleting entire rows and losing valid data, we turned only those impossible cells into `NaN` (13 cells with `infant_deaths > 1,000`, 16 with `under_five_deaths > 1,000`, 629 with `bmi` outside `[10, 60]`, 130 with `income_composition == 0.0`, and 26 with `schooling == 0.0`).

## SECTION: 4_MISSINGNESS_AND_IMPUTATION
Using `missingno` (Figure 1), we found that missing values are not random: 80.1% (181 out of 226) of missing healthcare spending (`total_expenditure`) happened in 2015 because of a reporting delay, and the rest came from North Korea (16/16), Somalia (16/16), and South Sudan (13/16). Missingness is also much higher in Low-Income countries (16.50% missing spending and 68.00% missing `hospital_beds_per_1000`, compared to 6.25% and 10.20% in High-Income countries, Table 3). Because of this pattern, we could not use Listwise Deletion (`dropna`), which drops 71.9% of the dataset (keeping only 823 of 2,928 rows) and erases 2015.

To test each imputation method fairly (Table 4 and Figure 2), we hid 15% (405 rows, `RANDOM_SEED = 42`) of known `total_expenditure` values and compared the errors. `SimpleImputer(median)` gave an MAE of 1.8212 and created an artificial spike at 5.75% (shrinking variance by -7.68% and forcing Egypt, Sweden, and the USA to 5.75% in 2015). Without `StandardScaler`, huge columns like `population` (in billions) overpower small columns when measuring distance, causing Unscaled `KNNImputer` to perform worse (MAE = 2.0465). Adding `StandardScaler` before `KNNImputer(k = 5, weights = "distance")` cut the error by 54.2% to MAE = 0.8342 (RMSE = 1.3687) while keeping the real distribution shape (variance shift only -2.67%).

## SECTION: 5_STATISTICS_AND_VISUAL_FINDINGS
We used Spearman, Kruskal-Wallis, and Mann-Whitney because the Shapiro-Wilk test showed that none of our nine variables followed a normal distribution (all p < 1e-10, Table 5). These rank-based tests are more suitable for skewed data. We also checked averages for 183 countries (Table 6) to avoid counting 16 repeated yearly records per country as independent observations.

Air pollution and life expectancy (Charts 1 and 2): We found that higher PM2.5 pollution is linked to lower life expectancy (country-mean Spearman rho = -0.403, p = 1.56e-8). Countries with low pollution (<15 µg/m³) had a median of 75.40 years, while highly polluted countries (>35 µg/m³) had 63.85 years — an 11.55-year drop (Kruskal-Wallis H = 462.67, p = 3.40e-101, epsilon^2 = 0.158, Table 7). Limitation: Country averages may hide local areas and industrial neighborhoods with much higher pollution.

Healthcare capacity and buffering (Charts 3 and 4): Countries with higher healthcare spending (rho = +0.372, p = 2.18e-7) and more hospital beds (rho = +0.625, p = 3.07e-21) generally have longer life expectancy. Even in highly polluted countries (>= 21.79 µg/m³, n = 1,464), those with stronger healthcare systems had 8.30 more median years of life expectancy (72.50 vs. 64.20 years; Mann-Whitney U = 342,570.0, p = 7.04e-36). Limitations: 35.21% of hospital-bed data was estimated by KNN imputation (observed-only panel rho = +0.409 vs. +0.577 imputed), and correlation does not mean causation because wealth and education (schooling rho = +0.847) also affect the results.

Urbanization and 16-year trends (Chart 5): Countries with higher urbanization tend to have longer life expectancy (country-mean Spearman rho = +0.694, p = 1.13e-27). From 2000 to 2015, PM2.5 pollution decreased in high-income countries but remained above 30 µg/m³ in low and lower-middle-income countries. Limitation: Urbanization mainly reflects better income, sanitation, and access to clinics rather than proving city density directly extends life.

## SECTION: 6_ETHICS_AND_CONCLUSION
Our cleaning, merging, and imputation choices affected specific columns and groups (Tables 8 and 9). First, we excluded 10 small countries (`Cook Islands`, `Niue`, `Nauru`, `Tuvalu`, `Marshall Islands`, `Palau`, `Dominica`, `Saint Kitts and Nevis`, `Monaco`, and `San Marino`) because they had missing `life_expectancy` data in 2013 and lacked World Bank records. This means some small Pacific islands, which are vulnerable to climate change, were not included in our study. Second, many `hospital_beds_per_1000` (68.0% in Low-Income countries) and `total_expenditure` values (16/16 years in `Somalia` and `North Korea`, and 13/16 in `South Sudan`) were missing, so we estimated them using Scaled `KNNImputer`. While this preserved the 0.74 Low-Income bed median instead of jumping to the 2.84 global median, using data from peaceful peer countries might give higher estimates than the real values in conflict areas.

Third, in the `bmi` column, some values were actually adult overweight percentages instead of average BMI. Our decision to recode values above 60 to `NaN` affected High-Income countries (36.1% post-clean `NaN`) more than Lower-Middle-Income countries (13.9%), so we did not use `bmi` as a main driver. Fourth, regarding privacy and fairness, country-level averages in `pm25_ug_m3` and health tables help protect people's individual privacy, but citizens cannot choose whether their satellite pollution and national health data are collected. Also, `hospital_beds_per_1000` are usually concentrated in big cities, while rural and poor areas may face high pollution with much less access to healthcare.

Conclusion: Our study of 183 countries from 2000 to 2015 found that ambient PM2.5 air pollution is linked to lower life expectancy, while stronger healthcare spending, hospital bed capacity, and urbanization are linked to longer lives. Strong healthcare systems may help reduce the negative impact of pollution (+8.30 median years in high-PM2.5 settings), but observational confounding and reporting gaps in low-income and conflict countries should always be considered.
