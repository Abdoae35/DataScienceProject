# Team Submission Guide 08 — Report Blueprint (8–10 Pages), 12-Minute Presentation Plan & 15-Mark Oral Defense Prep

> **CRITICAL ACADEMIC INTEGRITY REMINDER (Section 5 of Guidelines):**  
> *"Not allowed: Submitting AI-written report text as your own."*  
> **Write every paragraph of `report.pdf` in your own words as a team.** Use the blueprint below as your structural checklist, exact verified statistics sheet, and chart placement map so your team writes an **8–10 page** report quickly without missing a single rubric mark!

---

## 1. Page-by-Page Blueprint for `report.pdf` (Strictly 8 to 10 Pages + 2 Appendices)

Per **Section 6 & Section 9**, the main report body must be **8 to 10 pages** (Appendices A & B come *after* page 8–10), **every finding must cite a concrete number and a limitation**, and **ethics must name exact columns, groups, and decisions**.

| Section & Target Length | What Your Team Should Write (In Your Own Words) | Exact Verified Numbers / Tables / Charts to Include |
|---|---|---|
| **1. Title, Abstract & Research Question**<br>*(~1.0 page — Page 1)* | • Project title, team members, course header.<br>• Real-world motivation: why air pollution (`PM2.5`), urbanization, and healthcare/hospital capacity must be studied together.<br>• State the **testable research question** and formal hypotheses ($H_0$ vs. $H_1$) from Section 1.1 of `notebook.ipynb`. | • Scope: `183` sovereign countries (`2,928` country-years, `2000–2015`) after cleaning `2,938` raw WHO rows and `4,256` World Bank API records per indicator. |
| **2. Data Sources, Provenance & Integration**<br>*(~1.5 pages — Pages 2–2.5)* | • Describe **Source A** (WHO Life Expectancy CSV, `2,938 × 22`, WHO/UN Open Data) and **Source B** (World Bank REST API v2: `EN.ATM.PM25.MC.M3`, `SP.URB.TOTL.IN.ZS`, `SH.MED.BEDS.ZS`, plus `/v2/country` metadata, CC BY 4.0).<br>• Explain batch caching (`date=2000:2015&per_page=20000` saved to `data/raw/` — never per-row queries).<br>• Explain two-stage **country harmonization** (Unicode accent stripping + regex + 22-country geopolitical dictionary) and `validate="one_to_one"` merge. | • Include condensed **Table 2A (Before vs. After Data Audit)**.<br>• Cite that naive merging loses **`416` rows (`26` countries, `14.21%`)** including Egypt, USA, UK, Turkey, Iran, and South Korea, whereas harmonization achieves **`2,928 / 2,928` (`100.0%`)** coverage. |
| **3. Programmatic Cleaning Pipeline**<br>*(~1.5 pages — Pages 2.5–4)* | • Walk through all 5 cleaning pillars: regex header normalization (`8` broken headers $\rightarrow$ `0`), string trimming, dtype & `record_date` casting, duplicate checks (`0`), and dropping `10` single-year (`2013`) microstate rows missing target `life_expectancy`.<br>• Explain **why domain/sentinel rules beat blind `1.5 * IQR` deletion** (`life_expectancy` IQR flags `10` real HIV-crisis years, while `bmi` IQR flags `0` despite `BMI = 1.0`). | • Cite exact cells recoded to `NaN`: `infant_deaths > 1000` (`13`), `under_five_deaths > 1000` (`16`), `bmi` outside `[10, 60]` (`629`), `income_composition == 0.0` (`130`), `schooling == 0.0` (`26`). |
| **4. Missingness Diagnosis & Imputation Benchmark**<br>*(~1.5 pages — Pages 4–5.5)* | • Embed the **`missingno` figure** and explain why missingness is **MAR (not MCAR)**: `181 / 226` (`80.1%`) missing `total_expenditure` rows are in `2015`, plus `Low income` nations have `16.5%` missing expenditure and `68.0%` missing hospital beds.<br>• Compare all 5 methods using the `15%` holdout test (`n = 405`, `seed = 42`), explain why `StandardScaler` must precede `KNNImputer`, and embed the **Before-vs-After KDE & Boxplot chart**. | • Include **Table 3B**: `Scaled KNNImputer` `MAE = 0.8342` (`54.2%` better than `SimpleImputer(median)` `MAE = 1.8212`, and better than `Unscaled KNN` `MAE = 2.0465`), variance shift `-2.67%` vs. `-7.68%` (`SimpleImputer`) and `-22.23%` (`Listwise Deletion`, which drops `71.9%` of rows). |
| **5. Statistical Analysis & Visual Findings**<br>*(~2.5–3.0 pages — Pages 5.5–8.5)* | • Explain non-normality (`Shapiro-Wilk p < 1e-10` in **Table 4A**) justifying Spearman $\rho$, Kruskal-Wallis, and Mann-Whitney $U$.<br>• Embed **Charts 1–5** and discuss the 4 core findings — making sure **every single finding states an exact number AND a limitation**! | • **Finding 1 (`PM2.5`):** $\rho_{\text{country}} = -0.403$ ($p = 1.56 \times 10^{-8}$); `11.55`-yr median drop Low vs. High PM2.5 (`H = 462.67, p = 3.40e-101, epsilon^2 = 0.158`). *Limitation:* national ecological average.<br>• **Finding 2 (Healthcare & Beds):** Spend $\rho_{\text{country}} = +0.372$; Beds $\rho_{\text{country}} = +0.625$. *Limitation:* KNN imputation shifts panel bed $\rho$ from `+0.409` (observed) to `+0.577`.<br>• **Finding 3 (Buffering):** `+8.30`-yr median buffer in High-PM2.5 (`72.50` vs. `64.20` yrs, `U = 342,570, p = 7.04e-36`; `+5.50` yrs on spend alone). *Limitation:* observational confounding with schooling/GDP.<br>• **Finding 4 (Urbanization):** $\rho_{\text{country}} = +0.694$ ($p = 1.13 \times 10^{-27}$). *Limitation:* proxy for infrastructure/income. |
| **6. Ethical Evaluation & Conclusion**<br>*(~1.5 pages — Pages 8.5–10)* | • Present **Table 5A**, **Table 5B**, and the **4-row Column → Group → Decision Ethics Matrix** (Microstate exclusion, Low-Income/Conflict-State KNN imputation amplification on `Somalia`/`North Korea`/`South Sudan`, High-Income `bmi > 60` recoding bias `36.1%`, and Privacy/Consent/Ecological Fallacy).<br>• End with a concise 1-paragraph conclusion answering the research question. | • Cite `Low income` `hospital_beds_per_1000` `68.0%` imputed (`0.74` preserved by Scaled KNN vs. `2.84` global-median counterfactual), `10` excluded 2013 microstates, and `36.1%` High-Income `bmi` recoding rate. |

---

## 2. Mandatory Report Appendices (Placed After Page 8–10)

### Appendix A — AI-Use Log (Required by Section 5 & Section 6)
Adapt and include the complete disclosure table tracked in [00_step_by_step_project_log.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/00_step_by_step_project_log.md) covering:
1. **Tool Used** (`Antigravity AI Assistant`)
2. **Task** (Batch API caching script, Pre/Post audit functions, Regex/Country harmonization, Imputation holdout benchmark, `scipy.stats` & Seaborn plotting scaffolding, Subgroup ethics audit)
3. **What the Team Checked & Modified** (e.g., replacing blind `1.5*IQR` row deletion with domain-bound `NaN` recoding; wrapping `KNNImputer` in `StandardScaler`; adding `n=183` country-average and observed-only sensitivity checks; writing all report text independently)
4. **How the Team Verified It** (Offline cache re-run tests, `validate="one_to_one"` merge assertions, `15%` masked holdout MAE/RMSE check, manual verification of `Egypt 2014/2015` records, clean-kernel `Restart & Run All` test).

### Appendix B — Individual Member Contributions (Required by Section 6 & Verified Against Peer Evaluation)
Include a clear table listing every team member (`5–7` students), their exact owned pipeline component, code cells reviewed/tested, report section authored in their own words, and presentation segment delivered — ensuring it matches each student's confidential peer evaluation!

---

## 3. 12-Minute Live Presentation + Short Notebook Demo Plan (+ 7 Min Q&A)

Per **Section 6**, every member **must speak** and **answer at least one question** about the code and methodology. Rehearse with a stopwatch to finish at **11:30–11:45** (never exceed 12:00!).

| Time | Segment | Speaker (5–7 Member Mapping) | Key Content to Show |
|---|---|---|---|
| `0:00 – 1:30` | **1. Hook, Research Question & Data Sources** | **Member 1** | Motivation, testable question ($H_0/H_1$), WHO CSV (`2,938 × 22`) + World Bank batch API (`PM2.5`, `Urbanization`, `Hospital Beds`), offline local cache rule. |
| `1:30 – 3:30` | **2. Cleaning & Country Harmonization** | **Member 2** *(split with **Member 3** if 6–7)* | 8 broken headers $\rightarrow$ 0, why domain rules beat blind `1.5*IQR` (`BMI` & HIV-crisis examples), removing 79 WB aggregates, rescuing `416` rows (`26` countries) via Unicode/regex + lookup map (`Table 2A`). |
| `3:30 – 5:30` | **3. Missingness & Imputation Benchmark** | **Member 3 or 4** | `missingno` chart (`80.1%` of missing expenditure in `2015`; `68%` missing beds in Low-Income), `15%` holdout test (`Scaled KNN` `MAE = 0.834` vs. `SimpleImputer` `1.821` vs. `Unscaled KNN` `2.047`), Before/After KDE spike plot. |
| `5:30 – 8:00` | **4. Statistical Findings & Charts 1–5** | **Member 4 or 5** *(split with **Member 6** if 6–7)* | Non-normality $\rightarrow$ Spearman/Kruskal/Mann-Whitney; `11.55`-yr `PM2.5` drop (`Chart 2`); `+8.30`-yr Healthcare Buffering violin plot (`Chart 4`); 16-year inequality trend (`Chart 5`) — **state 1 limitation per finding!** |
| `8:00 – 9:45` | **5. Dataset & Pipeline Ethics** | **Member 5 or 6/7** | `Table 5A/5B`: `10` excluded SIDS microstates, `Somalia`/`North Korea` `100%` imputed health spending, `36.1%` High-Income `bmi > 60` recoding, ecological fallacy in rural vs. capital hospital beds. |
| `9:45 – 11:45` | **6. Live Notebook Demo (2 Minutes)** | **Final Speaker** | Have `notebook.ipynb` already open locally! Scroll smoothly to show `[LOCAL CACHE]` loading, run Cell 11 (`Egypt 2014` merged row + `validate="one_to_one"`), and run Cell 21/26 (`Mann-Whitney buffering test` + `Chart 4`) live in `< 5` seconds! *(Keep static backup screenshots in slides just in case projector/laptop lags.)* |

---

## 4. Master 15-Mark Individual Oral Defense Checklist (Preventing the `< 6/15` Cap!)

Remember the **Understanding Rule (Section 7)**: the TA asks **every student** three 5-mark questions:
1. **Explain your own part (5 marks)**
2. **Explain a random notebook cell/decision chosen by the TA (5 marks)**
3. **Answer a "What-If" question (5 marks)**

Before presentation day, have every team member read guides `01` through `07` in `doc/` and practice answering these 6 high-probability TA "What-If" questions out loud:
1. *"What if the internet is disconnected during grading — does your API code crash?"* $\rightarrow$ No, `load_or_fetch_wb_json` checks `if cache_path.exists():` in `data/raw/` first (`[LOCAL CACHE]`).
2. *"What if you hadn't harmonized country names before `pd.merge`?"* $\rightarrow$ We lose `416` rows (`26` sovereign nations = `14.21%`), including Egypt, USA, UK, Turkey, Iran, and South Korea.
3. *"What if you deleted all `1.5 * IQR` outliers automatically?"* $\rightarrow$ We would erase genuine HIV/conflict mortality crises (`life_expectancy = 36.3` yrs) while completely missing `BMI = 1.0` (`0` IQR flags on `bmi`).
4. *"What if you ran `KNNImputer` without `StandardScaler`?"* $\rightarrow$ Raw `population` ($10^9$) dominates Euclidean distance; **Table 3B** proves `Unscaled KNN` (`MAE = 2.0465`) performs worse than `SimpleImputer` (`MAE = 1.8212`), whereas `Scaled KNN` achieves `MAE = 0.8342`.
5. *"What if you only ran Pearson correlation on all `2,928` rows?"* $\rightarrow$ Skewness/non-linearity distorts Pearson ($r = -0.288$ vs. Spearman $\rho = -0.407$ on `PM2.5`), and `16` repeated years per country inflate sample size — which is why we verified `n = 183` country averages ($\rho = -0.403, p = 1.56 \times 10^{-8}$).
6. *"What if a health minister used your Chart 4 to claim national hospital averages protect polluted industrial towns?"* $\rightarrow$ That commits the **ecological fallacy**: national `hospital_beds_per_1000` hides urban hospital concentration while industrial/slum communities suffer peak `PM2.5` with fewer local beds.
