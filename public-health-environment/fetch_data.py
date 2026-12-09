"""
CS414 Introduction to Data Science — Track 8: Public Health & Environment
Batch raw data acquisition script.

# AI-assisted: Programmatic batch fetcher that retrieves the untouched WHO Life Expectancy
# CSV and World Bank REST API v2 JSON indicators (2000-2015) once and caches them locally
# under data/raw/ so notebook re-runs never repeat live network calls or query per-row.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

# Strictly relative to this project folder (no machine-specific hardcoded paths)
PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

USER_AGENT = "CS414-DataScience-Project/1.0 (Academic Research)"

WHO_CSV_FILENAME = "Life Expectancy Data.csv"
WHO_CSV_URLS = [
    "https://raw.githubusercontent.com/EvidenceN/DataSets/master/Life%20Expectancy%20Data.csv",
    "https://raw.githubusercontent.com/selva86/datasets/master/Life_Expectancy_Data.csv",
]

# World Bank REST API v2 batch endpoints (all countries, 2000-2015, single page)
WB_ENDPOINTS = {
    "wb_countries_meta.json": [
        "https://api.worldbank.org/v2/country?format=json&per_page=500",
    ],
    "wb_pm25_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&format=json&per_page=20000",
        "https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&source=57&format=json&per_page=20000",
        "https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&source=2&format=json&per_page=20000",
    ],
    "wb_urbanization_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?date=2000:2015&format=json&per_page=20000",
    ],
    "wb_hospital_beds_raw.json": [
        "https://api.worldbank.org/v2/country/all/indicator/SH.MED.BEDS.ZS?date=2000:2015&format=json&per_page=20000",
    ],
}


def download_bytes(url: str, timeout: int = 45) -> bytes:
    """Fetch raw bytes from a URL with an explicit academic User-Agent."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def has_valid_wb_records(raw_bytes: bytes, is_country_meta: bool = False) -> tuple[bool, int, int]:
    """Check whether a World Bank v2 JSON payload contains valid records and non-null values."""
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


def fetch_who_csv(force: bool = False) -> None:
    """Download untouched WHO Life Expectancy CSV if not already cached in data/raw/."""
    dest = RAW_DIR / WHO_CSV_FILENAME
    if dest.exists() and not force:
        print(f"[CACHE HIT] {dest.relative_to(PROJECT_DIR)} already exists ({dest.stat().st_size:,} bytes).")
        return

    last_err: Exception | None = None
    for url in WHO_CSV_URLS:
        try:
            print(f"[FETCHING CSV] {url}")
            raw_bytes = download_bytes(url)
            text_preview = raw_bytes[:300].decode("utf-8", errors="replace")
            if "Country" not in text_preview or "Life expectancy" not in text_preview:
                raise ValueError("Downloaded file header does not match WHO Life Expectancy schema.")
            dest.write_bytes(raw_bytes)
            line_count = raw_bytes.decode("utf-8", errors="replace").count("\n")
            print(
                f"[SAVED CSV] {dest.relative_to(PROJECT_DIR)} "
                f"({len(raw_bytes):,} bytes, ~{line_count:,} lines) — saved untouched."
            )
            return
        except Exception as err:  # noqa: BLE001
            print(f"  -> Mirror failed ({err}); trying next fallback if available...")
            last_err = err

    raise RuntimeError(f"Could not download WHO CSV from mirrors: {last_err}")


def fetch_world_bank_jsons(force: bool = False) -> None:
    """Batch-fetch World Bank indicators (2000-2015) and save raw JSON responses locally."""
    for filename, candidate_urls in WB_ENDPOINTS.items():
        dest = RAW_DIR / filename
        is_meta = filename == "wb_countries_meta.json"

        if dest.exists() and not force:
            ok, total_recs, non_null = has_valid_wb_records(dest.read_bytes(), is_country_meta=is_meta)
            if ok:
                print(
                    f"[CACHE HIT] {dest.relative_to(PROJECT_DIR)} "
                    f"({total_recs:,} records, {non_null:,} non-null values)."
                )
                continue

        saved = False
        for url in candidate_urls:
            try:
                print(f"[FETCHING API] {url}")
                raw_bytes = download_bytes(url)
                ok, total_recs, non_null = has_valid_wb_records(raw_bytes, is_country_meta=is_meta)
                if not ok:
                    print(f"  -> Endpoint returned {total_recs} records ({non_null} non-null); trying fallback...")
                    continue
                dest.write_bytes(raw_bytes)
                print(
                    f"[SAVED JSON] {dest.relative_to(PROJECT_DIR)} "
                    f"({len(raw_bytes):,} bytes | {total_recs:,} records | {non_null:,} non-null)"
                )
                saved = True
                break
            except urllib.error.URLError as err:
                print(f"  -> Network/API error ({err}); trying next URL if available...")

        if not saved:
            raise RuntimeError(f"Failed to fetch valid World Bank payload for {filename}.")


def main() -> None:
    force = "--force" in sys.argv
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    fetch_who_csv(force=force)
    fetch_world_bank_jsons(force=force)
    print("\nAll raw datasets are cached locally in data/raw/ and untouched.")


if __name__ == "__main__":
    main()
