# Code Explanation Guide 01 — `fetch_data.py` (Part-by-Part & Line-by-Line)

**Target file:** [fetch_data.py](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/fetch_data.py)

Every team member should read this guide so you can confidently explain **any line** of [fetch_data.py](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/fetch_data.py) during the **15-mark TA oral Q&A**.

---

## High-Level Purpose of `fetch_data.py`
`fetch_data.py` has **one job**: download our two raw data sources (the **WHO CSV** and the **World Bank REST API JSON responses**) **once in bulk**, verify that the downloaded payloads are not empty/corrupted, and save the **exact untouched bytes** into `data/raw/`. If the files are already in `data/raw/`, it **skips downloading** so the project works offline without hammering the API.

---

## Part 1: Imports & Relative Folder Paths (Lines 10–23)

```python
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
```

### What Every Line Does & Why
- `from __future__ import annotations`: Lets Python evaluate type hints (like `tuple[bool, int, int]` or `Exception | None`) cleanly across Python 3 versions.
- `json`: Standard Python library used to parse the JSON responses returned by the World Bank API so we can check that they contain real records.
- `sys`: Lets us read command-line arguments (`sys.argv`), specifically checking if someone ran `python3 fetch_data.py --force` to force a fresh download.
- `urllib.request` & `urllib.error`: Python's built-in HTTP client. Using standard-library `urllib` here means `fetch_data.py` can run on **any** Python 3 installation even before third-party packages are installed!
- `Path(__file__).resolve().parent`:
  - `__file__` is the location of `fetch_data.py` itself.
  - `.resolve().parent` gets the folder containing `fetch_data.py` (`public-health-environment/`).
  - **Why this is critical for CS414 (Section 8.2):** Instead of hardcoding `/Users/macbookpro/...` or `C:\Users\...` (which loses marks!), building `RAW_DIR = PROJECT_DIR / "data" / "raw"` works automatically on **any Mac, Windows, Linux, or Colab machine**.

---

## Part 2: Constants & Batch API Endpoints (Lines 25–49)

```python
USER_AGENT = "CS414-DataScience-Project/1.0 (Academic Research)"

WHO_CSV_FILENAME = "Life Expectancy Data.csv"
WHO_CSV_URLS = [ ... ]

WB_ENDPOINTS = {
    "wb_countries_meta.json": [
        "https://api.worldbank.org/v2/country?format=json&per_page=500",
    ],
    "wb_pm25_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&format=json&per_page=20000",
        ...
    ],
    "wb_urbanization_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?date=2000:2015&format=json&per_page=20000",
    ],
    "wb_hospital_beds_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/SH.MED.BEDS.ZS?date=2000:2015&format=json&per_page=20000",
    ],
}
```

### What Every Part of the World Bank URL Means
Look closely at the query parameters in the World Bank URL:
`https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&format=json&per_page=20000`
1. `/v2/country/all/`: Requests **all countries at once** in a single batch call (instead of looping over 193 countries × 16 years = 3,088 separate HTTP calls, which Section 2 explicitly forbids!).
2. `/indicator/EN.ATM.PM25.MC.M3`: The official World Bank indicator code (`EN.ATM.PM25.MC.M3` = PM2.5 air pollution; `SP.URB.TOTL.IN.ZS` = Urbanization %; `SH.MED.BEDS.ZS` = Hospital beds per 1,000 people).
3. `date=2000:2015`: Restricts the date range to **2000 through 2015**, matching the exact 16 years covered by the WHO Life Expectancy CSV.
4. `format=json`: Tells World Bank to return structured **JSON** instead of default XML.
5. `per_page=20000`: By default, World Bank only returns 50 rows per page! Since `266 entities × 16 years = 4,256 records`, setting `per_page=20000` fetches **all 4,256 records in 1 single HTTP response** without needing multi-page loops.

---

## Part 3: Helper Function `download_bytes` (Lines 52–56)

```python
def download_bytes(url: str, timeout: int = 45) -> bytes:
    """Fetch raw bytes from a URL with an explicit academic User-Agent."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()
```

### What It Does & Why
- Creates an HTTP `GET` request attaching a polite `User-Agent` header (many public servers block default anonymous scripts without a `User-Agent`).
- Sets `timeout=45` seconds so the script never hangs forever on a slow connection.
- Returns **raw `bytes`** (`resp.read()`) without altering a single character, newline, or space — guaranteeing that `data/raw/` holds the **exact untouched raw file** as required by Section 3.2 & Section 8.4.

---

## Part 4: Helper Function `has_valid_wb_records` (Lines 59–74)

```python
def has_valid_wb_records(raw_bytes: bytes, is_country_meta: bool = False) -> tuple[bool, int, int]:
    try:
        payload = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return False, 0, 0

    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[1], list):
        return False, 0, 0

    records = payload[1]
    if is_country_meta:
        return len(records) > 100, len(records), len(records)

    non_null = sum(1 for r in records if isinstance(r, dict) and r.get("value") is not None)
    return non_null > 100, len(records), non_null
```

### What It Does & Why
- **Understanding World Bank v2 JSON anatomy:** Every valid World Bank API v2 JSON response is a **2-element Python `list`**:
  - `payload[0]` is a **metadata dictionary**, e.g. `{"page": 1, "pages": 1, "per_page": "20000", "total": 4256}`.
  - `payload[1]` is the **actual list of data dictionaries** (one dictionary per country-year).
- If an API error occurs (for example, wrong indicator code), World Bank still returns HTTP 200 OK, **but** returns a 1-element error message `[{"message": [...]}]` where `len(payload) < 2`!
- This function checks:
  1. Is it valid UTF-8 JSON?
  2. Is it a 2-element list where `payload[1]` is the list of records?
  3. Are there more than 100 actual non-null measurement values (`r.get("value") is not None`)?
- It returns a 3-tuple: `(is_valid, total_record_count, non_null_value_count)`.

---

## Part 5: `fetch_who_csv` & `fetch_world_bank_jsons` (Lines 77–141)

```python
def fetch_who_csv(force: bool = False) -> None:
    dest = RAW_DIR / WHO_CSV_FILENAME
    if dest.exists() and not force:
        print(f"[CACHE HIT] ...")
        return
    ...
```

### Key Logic Both Functions Share
1. **Cache Check First (`if dest.exists() and not force:`):**
   - Before touching the internet, it checks if the file is already saved inside `data/raw/`.
   - If yes, it prints `[CACHE HIT]` and returns immediately. This guarantees offline reproducibility!
2. **Schema Sanity Check Before Saving:**
   - For the CSV: verifies the first 300 bytes contain `"Country"` and `"Life expectancy"` (so an accidental HTML error page is never saved as `.csv`).
   - For the World Bank JSONs: calls `has_valid_wb_records(...)` before writing to disk.
3. **Exact Byte Write (`dest.write_bytes(raw_bytes)`):**
   - Writes the untouched raw bytes directly to `data/raw/<filename>`.

---

## Part 6: `main()` Entry Point (Lines 144–154)

```python
def main() -> None:
    force = "--force" in sys.argv
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    fetch_who_csv(force=force)
    fetch_world_bank_jsons(force=force)
```

- `mkdir(parents=True, exist_ok=True)` safely creates `data/raw/` and `data/processed/` if they don't exist yet, and does not crash if they already exist.
- `if __name__ == "__main__": main()` ensures `main()` only runs automatically when `fetch_data.py` is executed directly as a script (not if another file imports a helper function from it).

---

## Practice TA Oral Exam Questions on `fetch_data.py`

1. **Q: Why didn't you loop through the 2,938 rows of the CSV and call the World Bank API for each `(Country, Year)` row?**
   - **A:** Two reasons: (1) Section 2 of the project guidelines explicitly forbids per-row API requests (*"Request data per location, date range or batch — never per row"*), and (2) 2,938 separate HTTP calls would be slow and hit rate limits. Using `/country/all/indicator/<CODE>?date=2000:2015&per_page=20000` fetches the entire 16-year dataset for all countries in **one single batch request** per indicator.
2. **Q: What happens if the World Bank API server is down when the TA grades your project?**
   - **A:** Nothing breaks! Because the raw JSON responses are already saved locally in `data/raw/` and checked first (`if dest.exists()`), both `fetch_data.py` and `notebook.ipynb` read directly from the local cached files in `data/raw/` without needing internet access.
3. **Q: "What if" question — What would happen if we removed `&per_page=20000` from the World Bank API URL?**
   - **A:** World Bank API v2 defaults to `per_page=50`, so `payload[1]` would only contain the first **50 records** out of `4,256` (just one or two countries alphabetically!), silently missing 98.8% of the world unless we either paginated through 86 pages or set `per_page=20000`.
