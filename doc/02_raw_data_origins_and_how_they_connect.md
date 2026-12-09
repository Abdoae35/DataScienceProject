# Raw Data Guide 02 — Where Every File in `data/raw/` Came From & How They Connect

This document answers three critical questions for your team:
1. **Where exactly did each of the 5 files in `data/raw/` come from?**
2. **Why do these files look unrelated at first glance, and how are they actually connected?**
3. **Is this truly what the CS414 assignment asked for?**

---

## 1. Exact Origin of Every File in `data/raw/`

| File in `data/raw/` | Source Type | Exact Organization & URL | Licence | What Is Inside |
|---|---|---|---|---|
| [Life Expectancy Data.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/Life%20Expectancy%20Data.csv) | **Source A: CSV** | **WHO Global Health Observatory (GHO) & UN Data**, published on Kaggle as [Life Expectancy (WHO) by Kumar Rajarshi](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) *(downloaded via open mirror `https://raw.githubusercontent.com/EvidenceN/DataSets/master/Life%20Expectancy%20Data.csv` so no personal Kaggle API token is hardcoded)* | Public / Academic Open Data (WHO & UN Open Access) | **2,938 rows × 22 columns** covering **193 countries** across **2000–2015**: `Life expectancy `, `Adult Mortality`, `infant deaths`, `Total expenditure` (healthcare spending), immunizations, `GDP`, `Schooling`, `BMI`, `HIV/AIDS`, `Status`. |
| [wb_pm25_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_pm25_raw.json) | **Source B: Live REST API** | **Official World Bank Open Data API v2:**<br>`https://api.worldbank.org/v2/country/all/indicator/EN.ATM.PM25.MC.M3?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) | **4,256 JSON records** (`3,968` non-null) of **PM2.5 mean annual air pollution exposure** (`µg/m³`) for every country from **2000–2015**. |
| [wb_urbanization_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_urbanization_raw.json) | **Source B: Live REST API** | **Official World Bank Open Data API v2:**<br>`https://api.worldbank.org/v2/country/all/indicator/SP.URB.TOTL.IN.ZS?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) | **4,256 JSON records** (`4,240` non-null) of **Urban population (% of total population)** for every country from **2000–2015**. |
| [wb_hospital_beds_raw.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_hospital_beds_raw.json) | **Source B: Live REST API** | **Official World Bank Open Data API v2:**<br>`https://api.worldbank.org/v2/country/all/indicator/SH.MED.BEDS.ZS?date=2000:2015&format=json&per_page=20000` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) | **4,256 JSON records** (`2,437` non-null) of **Hospital beds (per 1,000 people)** — inpatient capacity across public, private, general, and specialized hospitals (**2000–2015**). |
| [wb_countries_meta.json](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/raw/wb_countries_meta.json) | **Source B: Live REST API (Helper Metadata)** | **Official World Bank Open Data API v2:**<br>`https://api.worldbank.org/v2/country?format=json&per_page=500` | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) | **296 JSON entries** giving each entity's ISO-3 code (`EGY`), official World Bank `region`, and `incomeLevel` — allowing us to filter out the **79 non-country aggregates** (`"World"`, `"Arab World"`, `"High income"`) where `region.id == "NA"`. |

---

## 2. Why They Look Unrelated Right Now — And How They Actually Snap Together!

When you open `data/raw/` right now, it is completely normal to think: *"Wait — one file is a CSV about diseases and life expectancy, and the others are nested JSON files about air pollution, urban population, and hospital beds! Are these even connected?"*

### Why They Look Separate in `data/raw/`
1. **Different file formats:** WHO data is a tabular `.csv`, while World Bank API responses are nested `.json` lists.
2. **One-indicator-per-endpoint API design:** In the World Bank REST API, each indicator (`PM2.5`, `Urbanization`, `Hospital beds`) lives at its own endpoint URL, so downloading them raw produces 3 indicator `.json` files plus 1 country-metadata `.json` file.
3. **Different country name spellings:** WHO writes `"Egypt"`, while World Bank writes `"Egypt, Arab Rep."`.

### Proof That They Are 100% Connected: Real Example (`Egypt` in `2014`)
Every single file measures the **exact same countries** across the **exact same years (`2000` to `2015`)**!  
Look at the actual raw record for **Egypt in 2014** extracted directly from all 5 files in your `data/raw/` folder:

| Raw File | Country Key in Raw File | Year Key | Real Value for Egypt (2014) | Role in Our Research Question |
|---|---|---|---|---|
| `Life Expectancy Data.csv` | `"Egypt"` | `"2014"` | `Life expectancy = 78` yrs<br>`Total expenditure = 5.64%`<br>`Adult Mortality = 161` | **Health Outcome** & **Healthcare Spending** |
| `wb_countries_meta.json` | `"Egypt, Arab Rep."` (`EGY`) | *(Static)* | `Region = MENA`<br>`Income = Lower middle income` | **Filters real countries** & adds World Bank income group |
| `wb_pm25_raw.json` | `"Egypt, Arab Rep."` (`EGY`) | `"2014"` | `PM2.5 = 43.60 µg/m³` | **Environmental Pollution Risk** |
| `wb_urbanization_raw.json` | `"Egypt, Arab Rep."` (`EGY`) | `"2014"` | `Urbanization = 42.68%` | **Urban Environment / Density** |
| `wb_hospital_beds_raw.json` | `"Egypt, Arab Rep."` (`EGY`) | `"2014"` | `Hospital beds = 1.34 per 1,000` | **Hospital Infrastructure Capacity** |

Once we harmonize `"Egypt, Arab Rep."` → `"Egypt"` in **Step 3** and merge on **`(Country, Year)`**, all 5 files lock together into **one unified table** where every `(Country, Year)` row has:
- **Public health outcomes** (WHO CSV)
- **Healthcare spending & hospital capacity** (WHO CSV + World Bank API)
- **Environmental conditions** (`PM2.5` air quality & `Urbanization %` from World Bank API)

---

## 3. Is This Truly What the Professor Asked For? (Direct Guideline Proof)

**Yes — 100%, word-for-word.** Check two exact passages in [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md):

1. **Section 2 — Mandatory Multi-Source Rule (Line 23):**
   > *"Projects based on a **single CSV file are not accepted**. Combine at least **two distinct data sources** (for example a CSV plus data from a REST API or JSON endpoint)..."*
   - The whole point of CS414 is taking **two separate real-world sources in different formats** (a CSV file + a REST API JSON endpoint) that were **never originally built together**, cleaning their inconsistencies, and merging them in Python!

2. **Section 4 — Approved Track 8 (Line 72):**
   > **Track:** `8. Public health & environment`  
   > **Data sources / facets:** `A · CSV WHO Life Expectancy (about 2,900 rows accepted for this track). B · API World Bank PM2.5 and urbanization indicators.`  
   > **Cleaning, imputation & analysis:** `Harmonize country names before merging; compare SimpleImputer against KNNImputer on healthcare expenditure; test health drivers.`

Notice how **literally every detail matches Track 8**:
- **Source A (`Life Expectancy Data.csv`):** The exact ~2,900-row WHO Life Expectancy CSV named by the instructor.
- **Source B (`wb_pm25_raw.json` & `wb_urbanization_raw.json`):** The exact World Bank `PM2.5` and `urbanization` API indicators named by the instructor — plus `wb_hospital_beds_raw.json` from the same World Bank API to support your hospital-capacity angle, and `wb_countries_meta.json` to filter out World Bank's non-country summary rows cleanly.
