# Code Explanation Guide 07 — `notebook.ipynb` Section 5 (Dataset-Specific & Pipeline-Induced Ethics Audit)

**Target file:** [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb) (Cells 28 through 30)

Every student on the team should read this guide so you can explain **how our own pipeline choices affected specific columns and vulnerable groups** during the **15-mark TA oral defense** (and score **10/10** on the Ethics rubric).

---

## Why Section 5 Is Built With Code (Not Just Generic Sentences)
Look closely at **Section 3.5** and **Section 7 (Rubric)** of [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md):
> *"evaluate privacy, consent and bias risks specific to your dataset, including bias your own cleaning and imputation decisions introduced. **Name the column, the group and the decision; general statements score in the lowest band.**"*

Instead of writing vague paragraphs about "data privacy is important", Section 5 runs a **programmatic Python audit (`cell-5-1-ethics-audit-code`)** comparing `merged_clean_df` (pre-imputation) against `final_df` (post-imputation) using the `total_expenditure_was_imputed` and `hospital_beds_was_imputed` boolean flags we saved in Step 4!

---

## Cell 29 (Code): Quantitative Subgroup & Fragile-State Bias Audit (`cell-5-1-ethics-audit-code`)

```python
for inc_tier in ["Low income", "Lower middle income", "Upper middle income", "High income"]:
    sub_post = final_df[final_df["wb_income_level"] == inc_tier]
    sub_pre = merged_clean_df.loc[sub_post.index]

    obs_beds = sub_pre["hospital_beds_per_1000"].dropna()
    imp_beds = sub_post.loc[sub_post["hospital_beds_was_imputed"], "hospital_beds_per_1000"]
    ...
```

### Line-by-Line Explanation
- `sub_post = final_df[final_df["wb_income_level"] == inc_tier]`: Slices the final imputed dataset into each World Bank income group (`Low income` `n=400`, `Lower middle income` `n=736`, `Upper middle income` `n=880`, `High income` `n=912`).
- `sub_pre = merged_clean_df.loc[sub_post.index]`: Grabs the **exact same rows before imputation** so we can compare what was *actually observed* (`obs_beds`, `obs_te`) against what `Scaled KNNImputer` *synthesized* (`imp_beds`, `imp_te`)!
- `100.0 * sub_post["hospital_beds_was_imputed"].mean()`: Because `True == 1` and `False == 0` in Python, taking `.mean() * 100` on a boolean column computes the exact percentage of imputed rows in that group (`68.0%` in `Low income` vs. `10.2%` in `High income`).
- `"Beds Global-Median Counterfactual": 2.84`: Shows what *would* have happened if we had chosen `SimpleImputer(median)`: every missing `Low income` row would have been assigned `2.84` beds/1,000 — **overstating Low-Income hospital capacity by `3.8×`** (`2.84` vs. actual observed `0.74`)! By contrast, `Scaled KNNImputer` predicted a median of **`0.74`** for missing `Low income` rows (`0.00` median shift!).
- **Fragile / Conflict States Loop (`Table 5B`):**
  - Audits `Democratic People's Republic of Korea` (`16/16` years imputed, mean `5.84%`), `Somalia` (`16/16` years imputed, mean `4.61%`), and `South Sudan` (`13/16` years imputed, mean `4.43%`).
  - Exposes a subtle ethical risk: even though `Scaled KNNImputer` beat `SimpleImputer`, borrowing values from peacetime neighbor countries with similar GDP/mortality can **overestimate formal government health ministry spending in countries experiencing active state collapse or civil war**!

---

## Cell 30 (Markdown): The 4 Specific Ethical Pillars (Exact Column → Group → Decision)

Memorize these **4 exact Column → Group → Decision examples** for your presentation and oral Q&A:

1. **Microstate Exclusion Bias:**
   - **Columns:** `life_expectancy`, `adult_mortality`, `wb_country_name`
   - **Group:** `10` Small-Island Developing States & European Microstates (`Cook Islands`, `Niue`, `Nauru`, `Tuvalu`, `Marshall Islands`, `Palau`, `Dominica`, `Saint Kitts and Nevis`, `Monaco`, `San Marino`)
   - **Our Decision:** Dropping `10` single-year (`2013`) rows missing target `life_expectancy` + `inner` merge with World Bank (`Cook Islands`, `Niue`, `Nauru` absent from World Bank).
   - **Harm:** Excludes climate-vulnerable Pacific islands from global environmental health conclusions.

2. **Asymmetric Reporting & Imputation Amplification Bias:**
   - **Columns:** `hospital_beds_per_1000`, `total_expenditure`
   - **Group:** `Low income` nations (`68.0%` missing beds; `16.5%` missing expenditure) & conflict states (`Somalia`, `North Korea`, `South Sudan`)
   - **Our Decision:** Multivariate `Scaled KNNImputer(k=5, weights="distance")`.
   - **Harm:** Slightly amplifies full-panel rank correlation between `hospital_beds_per_1000` and `life_expectancy` from `+0.409` (observed-only) to `+0.577` (imputed), and synthesizes `100%` of `Somalia` and `North Korea` health spending from external peers.

3. **Domain-Outlier Recoding Bias:**
   - **Columns:** `bmi`, `income_composition_of_resources`
   - **Group:** `High income` Western & Gulf nations (`36.1%` post-clean `bmi` `NaN` rate vs. `13.9%` in `Lower middle income`) & `Low income` nations (`20.0%` `income_composition == 0.0` sentinel rate)
   - **Our Decision:** Setting `bmi > 60` (`353` cells) and `bmi < 10` (`276` cells) to `NaN` before `KNNImputer`.
   - **Harm:** Because raw Kaggle WHO `bmi` mixed `% overweight adults (>= 25 kg/m²)` with mean BMI, capping at `60` disproportionately masked `High income` countries whose overweight prevalence exceeded `60%`.

4. **Privacy, Consent & Ecological Fallacy:**
   - **Columns:** `pm25_ug_m3`, `hospital_beds_per_1000`, `hiv_aids`, `adult_mortality`
   - **Group:** Rural and peri-urban slum communities within `Lower middle income` and `Low income` countries (e.g., industrial zones in `Egypt`, `India`, `Nigeria`)
   - **Our Decision:** Country-year macro aggregation (`183` countries × `16` years).
   - **Harm:** Zero personal re-identification risk, *but* citizens have no individual opt-out from satellite `PM2.5` estimates or national registries, and policy-makers reading national `hospital_beds_per_1000` averages can commit the **ecological fallacy** (assuming beds concentrated in capital cities protect polluted peri-urban districts).

---

## Practice TA Oral Exam Questions on Section 5 (Ethics)

1. **Q: Did your `Scaled KNNImputer` introduce ZERO bias, or did it still introduce some bias?**
   - **A:** Every imputation method introduces *some* bias! While `Scaled KNNImputer` avoided the massive `3.8×` distortion that `SimpleImputer(median)` would have inflicted on `Low income` hospital beds (`0.74` preserved vs. `2.84` global median), our audit proved two remaining biases: (1) for countries with `0` observed years like `Somalia` and `North Korea` (`16/16` imputed), KNN assumes their health spending matches peacetime peers with similar GDP/mortality; and (2) imputing `68%` of `Low income` hospital beds from health covariates boosted the global correlation from `+0.409` (observed-only) to `+0.577`.
2. **Q: Since there are no personal names or IDs in WHO/World Bank tables, why does ethics still matter here?**
   - **A:** Individual privacy is only one part of data ethics. Macro public-health datasets carry **group-level allocation and representation harms**: erasing Pacific microstates (`Tuvalu`, `Cook Islands`), misallocating hospital aid due to the **ecological fallacy** (urban bed concentration vs. rural/slum `PM2.5` exposure), and relying on `68%` imputed hospital data in `Low income` countries can directly distort international health policy.
