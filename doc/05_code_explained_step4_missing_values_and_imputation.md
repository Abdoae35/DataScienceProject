# Code Explanation Guide 05 — `notebook.ipynb` Section 3 (Missing-Value Diagnosis, Imputation Benchmark & Before/After Distributions)

**Target file:** [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) (Cells 14 through 18)  
**Final dataset created:** [merged_cleaned_imputed.csv](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/data/processed/merged_cleaned_imputed.csv) (`2,928` rows × `32` columns)

Every student on the team should read this guide so you can explain **how missingness was diagnosed**, **why `StandardScaler` must precede `KNNImputer`**, **how the `15%` holdout experiment works**, and **how each method changes the distribution** during the **15-mark TA oral defense**.

---

## Overview of What Section 3 Accomplishes
Section 3 satisfies **Section 3.3 (Missing Values)**, **Section 3 Minimum Requirement (Compare >=2 imputation methods + Before/After distribution plot)**, and **Track 8's explicit instruction** (*"compare `SimpleImputer` against `KNNImputer` on healthcare expenditure"*):

1. **Visualizes Missingness (`missingno`):** Plots a 2-panel `missingno.bar` and `missingno.matrix` figure sorted by `(year, wb_income_level)` and proves mathematically that missingness is **MAR (Missing At Random, conditional on reporting year `2015` and World Bank income level)** — **NOT** completely random (MCAR).
2. **Benchmarks 5 Strategies on `total_expenditure` (`226` real missing values):**
   - `Listwise Deletion` (`dropna`)
   - `SimpleImputer(strategy="mean")`
   - `SimpleImputer(strategy="median")`
   - `Unscaled KNNImputer(n_neighbors=5, weights="distance")` *(methodological control)*
   - `StandardScaler + KNNImputer(n_neighbors=5, weights="distance")` *(chosen winner)*
3. **Validates Objectively via a `15%` Masked Holdout Test (`RANDOM_SEED = 42`):** Masks `405` known `total_expenditure` rows, proving **Scaled `KNNImputer` cuts MAE by `54.2%`** (`0.834` vs. `1.821` percentage points for `SimpleImputer(median)`).
4. **Plots Before-vs-After Distributions & Exports Final Dataset:** Shows the KDE density overlay (exposing `SimpleImputer`'s artificial spike at `5.75%`) + comparative boxplots, records `*_was_imputed` boolean audit flags for Step 6 Ethics, verifies `0` remaining numeric `NaN`s, and saves `data/processed/merged_cleaned_imputed.csv`.

---

## Cell 15 (Code): `missingno` Visualization & MAR Diagnosis (`cell-3-1-missingno-diagnosis`)

```python
incomplete_cols = [
    col for col in merged_clean_df.columns if merged_clean_df[col].isna().sum() > 0
]
sorted_for_msno = merged_clean_df.sort_values(["year", "wb_income_level"]).reset_index(drop=True)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
msno.bar(sorted_for_msno[incomplete_cols], ax=axes[0], ...)
msno.matrix(sorted_for_msno[incomplete_cols], ax=axes[1], sparkline=False, ...)
```

### Line-by-Line Explanation & Key Findings
- **Why sort by `["year", "wb_income_level"]` before calling `msno.matrix`?**
  - By default, `merged_clean_df` is sorted alphabetically by country (`Afghanistan 2000..2015`, `Albania 2000..2015`, ...), which scatters `2015` into 183 tiny thin horizontal lines that are hard to see visually!
  - Sorting by `year` (`2000` at the top $\rightarrow$ `2015` at the bottom) and `wb_income_level` groups all `2015` records together at the bottom of `msno.matrix`, making the **white missingness band in `total_expenditure` for `2015`** jump right off the chart!
- **Two Critical MAR Discoveries Shown in Tables 3A & Year Breakdown:**
  1. **Temporal Publication-Lag Missingness:** **`181` out of `226` (`80.1%`)** missing `total_expenditure` rows happen in **`year == 2015`** (`98.9%` missing in 2015 vs. `< 2.2%` missing in 2000–2014). The remaining `45` missing rows come almost entirely from three conflict/isolated states: `Democratic People's Republic of Korea` (`16/16` years), `Somalia` (`16/16` years), and `South Sudan` (`13/16` years).
  2. **Socioeconomic Reporting Gradient:** `Low income` countries have **`16.50%`** missingness in `total_expenditure` (vs. **`6.25%`** in `High income`) and **`68.00%`** missingness in `hospital_beds_per_1000` (vs. **`10.20%`** in `High income` — nearly **6.7× higher**!).
  - **Why this rules out Listwise Deletion (`dropna`):** Calling `dropna()` wipes out almost the entire year `2015` AND systematically erases Low-Income countries!

---

## Cell 16 (Code): Imputation Benchmark & `15%` Masked Holdout Validation (`cell-3-2-imputation-benchmark`)

### 1. How the `15%` Masked Holdout Validation Works
```python
rng = np.random.default_rng(RANDOM_SEED)
observed_te_indices = X_full.index[X_full["total_expenditure"].notna()].to_numpy()
holdout_size = int(0.15 * len(observed_te_indices))
holdout_idx = rng.choice(observed_te_indices, size=holdout_size, replace=False)
y_holdout_true = X_full.loc[holdout_idx, "total_expenditure"].to_numpy()

X_masked = X_full.copy()
X_masked.loc[holdout_idx, "total_expenditure"] = np.nan
```
- **Why do we mask `15%` of *known* rows?** For the `226` rows that are *truly* missing in the raw CSV, nobody knows their true values — so you cannot compute error on them directly! By temporarily hiding `15%` (`405` rows) of *known* `total_expenditure` values using fixed `RANDOM_SEED = 42`, letting each imputer predict those `405` hidden values, and comparing predictions against `y_holdout_true`, we measure exact **MAE** (Mean Absolute Error) and **RMSE** (Root Mean Squared Error)!

### 2. Why `run_scaled_knn_imputation` Uses `StandardScaler` First
```python
def run_scaled_knn_imputation(df_num: pd.DataFrame, n_neighbors: int = 5) -> pd.DataFrame:
    scaler = StandardScaler()
    scaled_arr = scaler.fit_transform(df_num)
    knn = KNNImputer(n_neighbors=n_neighbors, weights="distance")
    imputed_scaled_arr = knn.fit_transform(scaled_arr)
    imputed_orig_arr = scaler.inverse_transform(imputed_scaled_arr)
    return pd.DataFrame(imputed_orig_arr, columns=df_num.columns, index=df_num.index)
```
- **`KNNImputer` finds the `k = 5` closest rows using Euclidean distance** across all 23 numeric columns:
  $$d(x_i, x_j) = \sqrt{\sum_{m} (x_{i,m} - x_{j,m})^2}$$
- Without `StandardScaler`, `population` ranges up to **`1,290,000,000`** ($10^9$) and `gdp` up to **`119,000`**, whereas `schooling` (`2.8–20.7`) and `income_composition` (`0.25–0.95`) are tiny numbers! So **Unscaled `KNNImputer`** ignores health and education indicators and picks neighbors almost solely by raw population size!
- `StandardScaler()` transforms every feature to **mean `0` and standard deviation `1`** (`z-score`) *before* computing neighbor distances (`weights="distance"` gives closer neighbors higher weight), and `scaler.inverse_transform(...)` converts every imputed number cleanly back into its original real-world unit (`%`, `years`, `µg/m³`, `beds per 1,000`).

### 3. Real `2015` Country Sanity Check (`Egypt` vs. `United States` vs. `Sweden`)
- In `2014`, actual healthcare expenditure was `5.64%` in `Egypt` vs. `~17.14%` in `United States of America` and `~11.93%` in `Sweden`.
- In `2015` (where WHO's `total_expenditure` is `NaN`), `SimpleImputer(median)` assigns the exact same **`5.75%`** to Egypt, the USA, and Sweden alike — underestimating US healthcare spending by more than `11` percentage points!
- **Scaled `KNNImputer`** matches each country to its own `2010–2014` rows and structural peers, reconstructing realistic `2015` values tailored to each country's profile.

---

## Cell 17 (Code): Before-vs-After Distribution Plot & Final Export (`cell-3-3-distribution-plot-and-export`)

- **Panel A (`sns.kdeplot`):** Overlays three smooth density curves:
  1. **Solid dark curve:** Before Imputation (`Observed, n = 2,702`)
  2. **Dashed red curve:** After `SimpleImputer(median = 5.75%, n = 2,928)` — clearly shows a **tall artificial spike at `5.75%`** because all `226` missing values were dumped onto one single number, shrinking variance by **`-7.68%`**!
  3. **Dash-dot green curve:** After `Scaled KNNImputer(k = 5, n = 2,928)` — overlaps the original distribution smoothly without an artificial spike (variance shift is only **`-2.67%`**, vs. **`-22.23%`** for full Listwise Deletion)!
- **Panel B (`sns.boxplot` with diamond means):** Compares quartiles, IQR spread, whiskers, and mean diamonds across all strategies with explicit measurement units (`% of Total Government Expenditure`).
- **Audit Flags Preserved for Step 6 Ethics (`*_was_imputed`):**
  ```python
  final_df["total_expenditure_was_imputed"] = final_df["total_expenditure"].isna()
  final_df["hospital_beds_was_imputed"] = final_df["hospital_beds_per_1000"].isna()
  ```
  Saving these boolean columns before overwriting `NaN`s lets us track *exactly* which observations were imputed when evaluating algorithmic bias in Step 6!
- Exports `data/processed/merged_cleaned_imputed.csv` and runs `assert remaining_nans == 0`.

---

## Practice TA Oral Exam Questions on Section 3

1. **Q: Why did you choose `KNNImputer` over `SimpleImputer(median)` when `SimpleImputer` is simpler and faster?**
   - **A:** Three empirical reasons from our notebook: (1) On a `15%` masked holdout test (`seed = 42`), Scaled `KNNImputer` cut MAE by **54.2%** (`0.834` vs. `1.821` percentage points); (2) `SimpleImputer(median)` injects `226` identical copies of `5.75%`, creating an artificial density spike and shrinking variance by `-7.66%`; and (3) because `80.1%` of missing `total_expenditure` values are in `2015`, Scaled `KNNImputer` leverages each country's `2010–2014` trajectory instead of forcing high-spending countries like the USA (`~17%`) down to `5.75%`.
2. **Q: What happens if you run `KNNImputer` directly on the merged table WITHOUT `StandardScaler`?**
   - **A:** We actually tested `Unscaled KNNImputer` as Strategy 4 in **Table 3B**! Because `population` is in hundreds of millions ($10^8$–$10^9$) while `life_expectancy` ($36$–$89$) and `income_composition` ($0.25$–$0.95$) are orders of magnitude smaller, unscaled Euclidean distance matches countries almost exclusively by population size rather than health or income similarity, dramatically worsening holdout MAE and RMSE.
3. **Q: "What if" question — What happens in `KNNImputer` if we change `n_neighbors` to `k = 1` vs. `k = 500`?**
   - **A:** At **`k = 1`**, each missing value copies the single closest neighbor (`high variance / sensitive to noise or anomalies` in that one neighbor). At **`k = 500`** (nearly a fifth of the entire dataset), `KNNImputer` averages across hundreds of dissimilar countries across different continents and income tiers, causing predictions to collapse toward the global mean just like `SimpleImputer` (`high bias / variance shrinkage`)! `k = 5` with `weights="distance"` balances local fidelity with noise smoothing.
