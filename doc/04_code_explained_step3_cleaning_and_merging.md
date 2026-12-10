# Code Explanation Guide 04 — `notebook.ipynb` Section 2 (Programmatic Cleaning, Country Harmonization, Merging & Post-Clean Audit)

**Target file:** [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) (Cells 7 through 13)  
**Output checkpoint created:** [merged_cleaned_pre_imputation.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/processed/merged_cleaned_pre_imputation.csv) (`2,928` rows × `30` columns)

Every student on the team should study this guide so you can explain **every regex, type conversion, outlier rule, harmonization rule, and merge validation** during the **15-mark TA oral Q&A**.

---

## Overview of What Section 2 Accomplishes
Section 2 fulfills **Section 3.1 (Programmatic Merging)**, **Section 3.2 (All 5 Cleaning Pillars)**, **Section 3 Minimum Requirement (Before-and-After Data Audit Table)**, and **Track 8's Country Harmonization Requirement** — while leaving `data/raw/` 100% untouched:

1. **Cleans Source A (WHO CSV):** Standardizes all 22 headers with regex (`8` broken headers $\rightarrow$ `0`), cleans strings, parses `year` and `record_date` (`datetime64`), casts `status` to `category`, removes the `10` single-year (`2013`) microstate rows missing our target `life_expectancy`, and converts impossible unit/sentinel errors (`infant_deaths > 1000`, `under_five_deaths > 1000`, `bmi` outside `[10, 60]`, and `0.0` sentinel codes in `income_composition_of_resources` / `schooling`) into `NaN` rather than blindly deleting valid extreme countries.
2. **Cleans Source B (World Bank JSONs):** Strips out all `79` non-country regional/income aggregates (`region_id == "NA"`), casts `date` (`str`) $\rightarrow$ `year` (`int64`), validates domain ranges, and combines `pm25_ug_m3`, `urbanization_pct`, `hospital_beds_per_1000`, `wb_region`, and `wb_income_level` into one tidy `3,472 × 8` sovereign-country panel (`217` countries × `16` years).
3. **Harmonizes Country Names & Merges 1-to-1:** Uses Unicode accent stripping + regex rules + an audited geopolitical mapping dictionary to rescue **26 sovereign countries (`416` rows, `14.21%`)** that fail a naive join, achieving **100.0% merge coverage (`2,928 / 2,928` rows)** verified with `validate="one_to_one"`.
4. **Prints Before-vs-After Cleaning Audit Tables:** Reuses Section 1's audit functions to compare raw vs. cleaned vs. merged tables side-by-side.

---

## Cell 8 (Code): Cleaning Source A — WHO CSV (`cell-2-1-clean-who`)

### 1. Regex Header & String Standardization
```python
def to_clean_snake_case(raw_col: str) -> str:
    cleaned = raw_col.strip().lower()
    cleaned = re.sub(r"[^a-z0-9]+", "_", cleaned)
    return cleaned.strip("_")

who_clean_df = who_raw_df.copy()
raw_to_clean_cols = {col: to_clean_snake_case(col) for col in who_clean_df.columns}
who_clean_df = who_clean_df.rename(columns=raw_to_clean_cols)
```
- **Why `.copy()` first?** Ensures `who_raw_df` in memory stays untouched so we can still compare `who_raw_df` against `who_clean_df` in Cell 13's Before-vs-After Audit!
- **How the regex `r"[^a-z0-9]+"` works:**
  - `raw_col.strip().lower()` removes leading/trailing spaces and lowercases letters (`" thinness  1-19 years"` $\rightarrow$ `"thinness  1-19 years"`, `" HIV/AIDS"` $\rightarrow$ `"hiv/aids"`).
  - `re.sub(r"[^a-z0-9]+", "_", cleaned)` replaces **one or more (`+`) characters that are NOT (`^`) lowercase letters or digits** (including double spaces, hyphens `-`, and slashes `/`) with a **single underscore `_`**!
  - Result: `'Life expectancy '` $\rightarrow$ `'life_expectancy'`, `' BMI '` $\rightarrow$ `'bmi'`, `' HIV/AIDS'` $\rightarrow$ `'hiv_aids'`, `' thinness  1-19 years'` $\rightarrow$ `'thinness_1_19_years'`.
- `str.replace(r"\s+", " ", regex=True)` collapses any repeated whitespace inside country names.

### 2. Data Types & Date Parsing
```python
who_clean_df["year"] = pd.to_numeric(who_clean_df["year"], errors="raise").astype("int64")
who_clean_df["record_date"] = pd.to_datetime(
    who_clean_df["year"].astype(str) + "-01-01", format="%Y-%m-%d"
)
who_clean_df["status"] = who_clean_df["status"].astype("category")
```
- `errors="raise"` on `year` guarantees we immediately catch if any row has a corrupted year, while `errors="coerce"` on the 19 numeric measurement columns safely turns any unparseable string into `NaN`.
- `record_date` builds a genuine `datetime64` timestamp (`2014-01-01`) for time-series operations.
- Casting `status` (`Developed` / `Developing`) to `"category"` reduces memory and enforces fixed factor levels for statistical tests and Seaborn plots.

### 3. Target Completeness Check (The 10 Single-Year Microstate Rows)
```python
missing_target_df = who_clean_df[who_clean_df["life_expectancy"].isna()]
who_clean_df = who_clean_df.dropna(subset=["life_expectancy"]).reset_index(drop=True)
```
- Exactly **10 rows** in the entire 2,938-row CSV are missing `life_expectancy` (`Cook Islands`, `Dominica`, `Marshall Islands`, `Monaco`, `Nauru`, `Niue`, `Palau`, `Saint Kitts and Nevis`, `San Marino`, `Tuvalu`).
- Every one of those 10 countries appears **only once (`2013`)** instead of 16 years, and is **also missing `adult_mortality`**.
- **Why we drop rows missing the target (`life_expectancy`) instead of imputing `life_expectancy`:** In data science, imputing your **dependent outcome variable ($Y$)** fabricates synthetic answers to your research question and artificially biases statistical tests! Instead, we drop those 10 incomplete target rows (`2,938` $\rightarrow$ `2,928` rows across `183` full 16-year countries) and explicitly record this exclusion for our **Step 6 Ethics Audit** (small-island microstate exclusion bias).

### 4. Principled Outlier & Sentinel Cleaning (Why Domain Rules Beat Blind `1.5 * IQR`)
Look at the **IQR Outlier Diagnostic Table** printed by Cell 8:
- On `life_expectancy`, `1.5 * IQR` flags **10 rows** (`36.3` to `44.0` years — real HIV/conflict mortality crises in Sierra Leone, Malawi, and Zambia). **Deleting those would erase real humanitarian crises!**
- On `bmi`, `1.5 * IQR` flags **0 rows** because `Q1 = 19.3` and `Q3 = 56.1` are so wide (`IQR = 36.8`) that even `BMI = 1.0` and `BMI = 77.6` fall inside `[Q1 - 1.5*IQR, Q3 + 1.5*IQR]`!
- Therefore, instead of blindly deleting `1.5 * IQR` rows, we convert **physically impossible unit/sentinel errors to `NaN`** (keeping the rest of each country's row intact!):
  1. `infant_deaths > 1000` (`13` cells) & `under_five_deaths > 1000` (`16` cells) $\rightarrow$ `NaN` (rates per 1,000 births cannot exceed 1,000; raw counts in thousands were mistakenly entered for India).
  2. `bmi < 10` or `bmi > 60` (`629` cells) $\rightarrow$ `NaN` (caused by decimal shifts and overweight-prevalence `%` mislabelling in the raw Kaggle WHO compilation).
  3. `income_composition_of_resources == 0.0` (`130` cells) & `schooling == 0.0` (`26` cells) $\rightarrow$ `NaN` (UN HDI indices are strictly positive; `0.0` was used as a missing-value placeholder code).

---

## Cell 9 (Code): Cleaning Source B — World Bank API JSON Tables (`cell-2-2-clean-wb`)

```python
wb_sovereign_meta = (
    wb_meta_clean[wb_meta_clean["region_id"] != "NA"][...]
)
valid_sovereign_iso3 = set(wb_sovereign_meta["iso3_code"])
```
- **Filtering out the 79 non-country aggregates:** In World Bank's `/v2/country` endpoint, regional and income summary rows (`"World"`, `"Arab World"`, `"High income"`, `"Africa Eastern and Southern"`) carry `region_id == "NA"`. Filtering `region_id != "NA"` leaves the exact **217 real sovereign countries/territories**.
- **`clean_wb_indicator_df`:** Filters each indicator (`PM2.5`, `Urbanization`, `Hospital beds`) to `valid_sovereign_iso3`, converts string `"date"` (`"2014"`) to `int64` `year` (`2014`) within `[2000, 2015]`, casts `value` to `float64`, and deduplicates `(iso3_code, year)`.
- **Combining indicators (`validate="one_to_one"`):** Merges the 3 cleaned indicators on `(iso3_code, year)` (`217 countries × 16 years = 3,472 rows`) and attaches `wb_country_name`, `wb_region`, and `wb_income_level`.
- **Domain assertions (`assert`):** Mathematically verifies `pm25_ug_m3 >= 0`, `0 <= urbanization_pct <= 100`, and `hospital_beds_per_1000 >= 0`.

---

## Cell 11 (Code): Two-Stage Country Harmonization & Validated Merge (`cell-2-4-harmonize-and-merge`)

### How `harmonize_who_country_name(who_name)` Works
If we merged naively on raw country strings, only `2,512 / 2,928` rows match — **losing 26 entire countries (`416` rows, `14.21%`)** including Egypt, the USA, the UK, Turkey, Iran, South Korea, and Tanzania! Our function resolves all 26 mismatches cleanly:
1. **Direct match check:** Returns immediately if `who_name` already matches World Bank (`157` countries).
2. **Explicit geopolitical & World Bank suffix map (`WHO_TO_WB_EXPLICIT_MAP`):** Maps `22` countries whose official names changed (`"Swaziland"` $\rightarrow$ `"Eswatini"`, `"Turkey"` $\rightarrow$ `"Turkiye"`, `"The former Yugoslav republic of Macedonia"` $\rightarrow$ `"North Macedonia"`) or where World Bank appends regime/article suffixes (`"Egypt"` $\rightarrow$ `"Egypt, Arab Rep."`, `"Bahamas"` $\rightarrow$ `"Bahamas, The"`, `"United States of America"` $\rightarrow$ `"United States"`).
3. **Programmatic Unicode + Regex normalization (handles the remaining 4 countries automatically without hardcoding):**
   - `unicodedata.normalize("NFKD", who_name).encode("ascii", "ignore").decode("ascii")` strips diacritics (`"Côte d'Ivoire"` $\rightarrow$ `"Cote d'Ivoire"`).
   - `re.sub(r"^Saint\s+", "St. ", ascii_name)` converts leading `"Saint "` to `"St. "` (`"Saint Lucia"` $\rightarrow$ `"St. Lucia"`, `"Saint Vincent and the Grenadines"` $\rightarrow$ `"St. Vincent and the Grenadines"`).
   - `re.sub(r"\s*\([^)]*\)\s*$", "", saint_norm)` strips trailing parenthetical UN qualifiers (`"Bolivia (Plurinational State of)"` $\rightarrow$ `"Bolivia"`).

### Validated 1-to-1 Merge
```python
merged_clean_df = pd.merge(
    who_clean_df,
    wb_clean_df,
    on=["wb_country_name", "year"],
    how="inner",
    validate="one_to_one",
)
```
- **`validate="one_to_one"`:** Forces `pandas` to verify mathematically that every `(wb_country_name, year)` key appears at most once on the left AND at most once on the right — preventing accidental duplicate row multiplication!
- **Result:** `2,928` rows × `30` columns (`100.0%` of all `183` full-panel WHO countries matched, with `0` missing values in `pm25_ug_m3` and `0` missing values in `urbanization_pct`, `226` real missing values in `total_expenditure`, and `1,031` real missing values in `hospital_beds_per_1000`).

---

## Cell 13 (Code): Before-vs-After Cleaning Data Audit (`cell-2-6-post-clean-audit`)
- Calls `summarize_datasets_audit` across 5 snapshots (`1. BEFORE WHO Raw`, `2. AFTER WHO Cleaned`, `3. BEFORE WB PM2.5 Raw`, `4. AFTER WB Combined Cleaned`, `5. MERGED Panel`) to produce **Table 2A**, proving:
  - Broken headers with extra spaces dropped from **`8` $\rightarrow$ `0`**.
  - World Bank non-country aggregates dropped from **`79` $\rightarrow$ `0`**.
  - String dates and categorical columns now carry clean `int64`, `datetime64`, `category`, and `float64` dtypes.
  - Why did total missing cells in WHO increase from `2,563` $\rightarrow$ `3,327` after cleaning? **Because converting `814` corrupted unit/sentinel entries (`BMI = 1.0`, `infant_deaths = 1800`, `HDI = 0.0`) into honest `NaN`s prevents garbage numbers from corrupting downstream statistics!** (And `10` completely unlabelled microstate rows were dropped).
- Exports `data/processed/merged_cleaned_pre_imputation.csv` using relative path `PROCESSED_DIR`.

---

## Practice TA Oral Exam Questions on Section 2

1. **Q: Why did total missing cells in the WHO dataset go UP (from `2,563` to `3,327`) after cleaning instead of going down?**
   - **A:** Cleaning happens *before* imputation! In the raw CSV, hundreds of corrupted measurements were disguised as numbers — such as `infant_deaths = 1,800` per 1,000 births, `BMI = 1.0` or `77.6`, and `0.0` placeholder codes in `income_composition_of_resources`. Converting impossible errors into `NaN` makes missingness *honest* instead of letting fake numbers distort correlations, while preserving the valid columns of those countries' rows.
2. **Q: Why didn't you just delete every row flagged by the `1.5 * IQR` outlier rule?**
   - **A:** Two reasons shown in our IQR table: (1) On `life_expectancy`, `1.5 * IQR` flags 10 genuine humanitarian-crisis observations (e.g., `36.3` years in Sierra Leone / Southern Africa HIV peak) — deleting them would introduce severe survivorship bias; (2) On `bmi`, `1.5 * IQR` flags `0` outliers because the raw IQR is artificially wide (`19.3` to `56.1`), failing to catch impossible values like `BMI = 1.0`! Domain bounds fix true unit errors without erasing real-world extremes.
3. **Q: "What if" question — What does `validate="one_to_one"` in `pd.merge` do, and what would happen if `wb_clean_df` accidentally had duplicate `(wb_country_name, year)` rows without it?**
   - **A:** Without `validate="one_to_one"`, `pd.merge` performs a many-to-many / one-to-many Cartesian join that silently duplicates country-year rows, inflating sample size $n$ and invalidating $p$-values. With `validate="one_to_one"`, `pandas` immediately raises a `MergeError` if either side has duplicate `(wb_country_name, year)` keys.
