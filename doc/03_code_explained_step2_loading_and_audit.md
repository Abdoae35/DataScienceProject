# Code Explanation Guide 03 — `notebook.ipynb` Section 1 (Research Goal, Raw Loading & Pre-Cleaning Audit)

**Target file:** [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) (Cells 1 through 6)

This guide explains **every cell, function, and line of code** added in **Step 2** so every student on your team can explain any part of Section 1 during the **15-mark TA oral defense**.

---

## Overview of What Section 1 Accomplishes
Before we clean or modify a single number, Section 1 does four required things from **Section 3.1** and **Section 8** of [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md):
1. States one **specific, testable research question** with explicit statistical hypotheses ($H_0$ vs $H_1$) and **provenance notes**.
2. Locks a **fixed random seed** (`RANDOM_SEED = 42`) and configures **strictly relative paths** (`Path("data/raw")`).
3. Loads both raw sources (`Life Expectancy Data.csv` and the cached World Bank REST API `.json` responses) **completely untouched** into `pandas` DataFrames using an **offline-first** loader.
4. Generates the mandatory **Before-Cleaning Data Audit Tables** (`Rows`, `Columns`, `Dtypes`, `Duplicates`, `Header Space Defects`, and `Missing Counts`) so we have an exact baseline before Step 3 cleaning.

---

## Cell 1 (Markdown): Research Question, Hypotheses & Provenance
- Defines our core research question connecting **healthcare capacity** (`Total expenditure`, `Hospital beds`), **urbanization** (`Urban population %`), and **air pollution** (`PM2.5`) to **national `Life expectancy`** (`2000–2015`).
- States formal null ($H_0$) and alternative ($H_1$) hypotheses that we will test with `scipy.stats` in Step 5.
- Lists the provenance table (origin organization, license, and local cache file path) right inside the notebook.

---

## Cell 2 (Code): Reproducible Setup & Relative Paths (`cell-1-1-setup`)

```python
RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

assert RAW_DIR.exists(), (
    "Relative folder 'data/raw' not found. Keep notebook.ipynb and data/ in the same directory."
)
```

### Line-by-Line Explanation
- `RANDOM_SEED = 42`: Defines one constant seed number (`42`) used everywhere randomness could occur (`random.seed`, `np.random.seed`, and later `sklearn` imputers or validation splits) so running the notebook twice always produces identical numbers (Section 8.3).
- `RAW_DIR = Path("data/raw")`: Creates a **relative path** pointing to `data/raw/` inside whatever folder `notebook.ipynb` is opened from.
  - Notice there is **no** `/Users/...`, **no** `C:\Users\...`, and **no** `drive.mount(...)` — satisfying Section 8.2.
- `PROCESSED_DIR.mkdir(parents=True, exist_ok=True)`: Ensures `data/processed/` exists without throwing an error if it is already there.
- `assert RAW_DIR.exists(), ...`: Immediately fails with a helpful human-readable message if someone moves `notebook.ipynb` away from the `data/` folder, instead of failing mysteriously later.
- `pd.set_option("display.max_columns", 30)`: Prevents `pandas` from hiding middle columns with `...` when displaying our 22-column WHO dataset.

---

## Cell 4 (Code): Offline-First Batch Loader & JSON Flattening (`cell-1-3-raw-loading`)

### Part A — `load_or_fetch_wb_json(filename, url)`
```python
def load_or_fetch_wb_json(filename: str, url: str) -> list:
    cache_path = RAW_DIR / filename
    if cache_path.exists():
        print(f"[LOCAL CACHE] Loaded {cache_path.as_posix()}")
        return json.loads(cache_path.read_text(encoding="utf-8"))

    print(f"[BATCH API FETCH] Requesting {url}")
    response = requests.get(
        url,
        headers={"User-Agent": "CS414-DataScience-Project/1.0"},
        timeout=45,
    )
    response.raise_for_status()
    cache_path.write_text(response.text, encoding="utf-8")
    return response.json()
```
- **What it does:** Checks `if cache_path.exists():` **first**.
  - Because `data/raw/wb_*.json` already exist locally, `notebook.ipynb` loads them directly from disk in milliseconds with **zero live HTTP requests**.
  - If someone deleted `data/raw/wb_pm25_raw.json`, it automatically falls back to `requests.get(url, timeout=45)` using the **batch URL** (`country/all`, `date=2000:2015`, `per_page=20000`), checks `response.raise_for_status()` (raises an exception on HTTP 4xx/5xx errors), and saves the raw response back to `data/raw/`.

### Part B — `flatten_raw_wb_indicator(payload)` & `flatten_raw_wb_countries_meta(payload)`
```python
def flatten_raw_wb_indicator(payload: list) -> pd.DataFrame:
    records = payload[1]
    rows = []
    for rec in records:
        rows.append(
            {
                "country_id": rec.get("country", {}).get("id"),
                "country_name": rec.get("country", {}).get("value"),
                "countryiso3code": rec.get("countryiso3code"),
                "date": rec.get("date"),  # Kept as raw string before cleaning
                "indicator_id": rec.get("indicator", {}).get("id"),
                "value": rec.get("value"),
            }
        )
    return pd.DataFrame(rows)
```
- **Why we need flattening:** A raw World Bank JSON record is **nested**:
  ```json
  {
    "indicator": {"id": "EN.ATM.PM25.MC.M3", "value": "PM2.5 air pollution..."},
    "country": {"id": "EG", "value": "Egypt, Arab Rep."},
    "countryiso3code": "EGY",
    "date": "2014",
    "value": 43.5968
  }
  ```
  If you call `pd.DataFrame(payload[1])` directly without extracting `"country"` and `"indicator"`, `pandas` puts raw Python `dict` objects inside the cells!
- Using `.get("country", {}).get("value")` safely extracts `"Egypt, Arab Rep."` into a flat column `"country_name"` without crashing if a dictionary key is missing.
- **Crucial detail:** Notice we **intentionally keep `"date"` as its raw string** (`"2014"`) and **keep all `79` regional aggregate rows and `None`/`NaN` values** at this stage! Why? Because Step 2 is the **Before-Cleaning Audit** — we must measure the raw data *as it arrived* before fixing anything in Step 3.

---

## Cell 6 (Code): Pre-Cleaning Data Audit Functions (`cell-1-5-pre-clean-audit`)

### Function 1 — `summarize_datasets_audit(named_dfs)`
Takes a dictionary of `{dataset_label: dataframe}` and computes one summary row per table:
- `df.shape[0]` and `df.shape[1]`: Exact row and column counts.
- `df.dtypes.astype(str).value_counts().to_dict()`: Counts how many columns have each data type (e.g., `float64: 18, int64: 2, str: 2`).
- `sum(1 for c in df.columns if c != c.strip() or "  " in c)`: Programmatically counts column headers with accidental leading/trailing spaces (`c != c.strip()`) or double internal spaces (`"  " in c`) — catching the **8 broken headers** in the WHO CSV!
- `int(df.duplicated().sum())`: Counts exact duplicate rows.
- `int(df.isna().sum().sum())`: Sums missing cells (`NaN` / `None`) across every column and divides by `rows * columns` for overall missingness %.

### Function 2 — `build_column_audit_table(df)`
Loops over every column in `df` to produce **Table 1B** (our 22-column WHO baseline):
- Uses `repr(col)` so invisible spaces in column names become visible in quotes (e.g., `'Life expectancy '` and `' thinness  1-19 years'`).
- Computes `Non-Null`, `Missing`, `Missing %`, and `Unique Non-Null` (`series.nunique(dropna=True)`).
- If the column is numeric (`pd.api.types.is_numeric_dtype(series)`), shows `min`, `median`, and `max` — which immediately reveals suspicious raw outliers like `BMI max=87.3` (impossible national average adult BMI!) and `infant deaths max=1800` (impossible per 1,000 rate!).

### Cross-Source Integration Diagnostics (Bottom of Cell 6)
- `who_raw_df.duplicated(subset=['Country', 'Year']).sum()`: Checks whether `(Country, Year)` is already a unique primary key in the WHO CSV (`0` duplicates).
- `wb_meta_raw_df[wb_meta_raw_df["region_id"] == "NA"]`: Uses World Bank's official metadata to count the **79 non-country aggregates** (`"World"`, `"Arab World"`, `"High income"`) mixed into the API data.
- `sorted(who_unique_countries - wb_sovereign_names)`: Uses Python **set subtraction** (`set_A - set_B`) to find the exact **30 WHO country names** that do not match World Bank sovereign country names directly!

---

## Practice TA Oral Exam Questions on Section 1

1. **Q: Why did you write `summarize_datasets_audit` and `build_column_audit_table` as reusable functions instead of just running `df.info()` once?**
   - **A:** Section 3 requires a **data-audit table before AND after cleaning**. Writing reusable functions ensures we measure the exact same metrics (rows, columns, dtypes, header defects, duplicates, missing counts) before cleaning in Section 1 and after cleaning/merging in Section 2 so the comparison is 100% consistent.
2. **Q: Why did you use `repr(col)` in the column audit table?**
   - **A:** Normal printing hides leading and trailing spaces (`Life expectancy ` looks identical to `Life expectancy`). `repr(col)` wraps strings in quotes (`'Life expectancy '`, `' thinness  1-19 years'`), proving visually why 8 column headers would cause `KeyError` bugs unless standardized.
3. **Q: "What if" question — What would happen if we merged `who_raw_df` with World Bank data right now using `pd.merge(..., on=["Country", "Year"])` without cleaning first?**
   - **A:** Two things would fail immediately: (1) It would raise a `TypeError` / fail to match years because WHO's `Year` is `int64` (`2014`) while World Bank's `date` is a `string` (`"2014"`), and (2) even after casting `date` to `int`, an inner merge on raw country names would silently **drop 30 entire countries (~450+ rows, ~15% of the dataset)** including Egypt, Iran, Vietnam, South Korea, the USA, and the UK due to spelling mismatches!
