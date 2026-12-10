# Team Study & Project Documentation Folder (`doc/`)

This `doc/` folder sits **outside** the submission folder (`public-health-environment/`) so your entire team can study every concept, trace every step we take, prepare for the **15-mark individual TA oral exam**, and maintain your mandatory **AI-Use Log** — while keeping `public-health-environment/` completely clean for final `.zip` submission.

## Files in This Folder (Updated After Every Step)

1. [00_step_by_step_project_log.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/00_step_by_step_project_log.md)
   - Complete chronological diary of **every step we have executed**, why we did it, what files changed, how we verified it, and the running **AI-Use Log** table for your final report appendix.
2. [01_code_explained_fetch_data.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/01_code_explained_fetch_data.md)
   - Part-by-part and line-by-line explanation of [fetch_data.py](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/fetch_data.py) in plain English, plus **TA Oral Q&A ("What-If" questions)** so any team member can explain every line.
3. [02_raw_data_origins_and_how_they_connect.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/02_raw_data_origins_and_how_they_connect.md)
   - Exact origin URLs and licenses for every file in `data/raw/`, a real **Egypt (2014)** walkthrough showing how the CSV and JSON files connect together, and proof against [CS414_Semester_Project_Guidelines.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/CS414_Semester_Project_Guidelines.md) that this matches Track 8 word-for-word.
4. [03_code_explained_step2_loading_and_audit.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/03_code_explained_step2_loading_and_audit.md)
   - Complete cell-by-cell and line-by-line guide to **Section 1 of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb)** (Research Question, Reproducible Setup, Offline-First Batch Loading, JSON Flattening, and Before-Cleaning Data Audit Tables), plus TA "What-If" oral exam Q&A.
5. [04_code_explained_step3_cleaning_and_merging.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/04_code_explained_step3_cleaning_and_merging.md)
   - Complete cell-by-cell and line-by-line guide to **Section 2 of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb)** (5-Pillar WHO & World Bank Cleaning, `1.5*IQR` vs. Domain Outlier Rules, Two-Stage Country Harmonization, Validated `one_to_one` Merge, and Before-vs-After Data Audit Tables), plus TA "What-If" oral exam Q&A.
6. [05_code_explained_step4_missing_values_and_imputation.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/05_code_explained_step4_missing_values_and_imputation.md)
   - Complete cell-by-cell and line-by-line guide to **Section 3 of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb)** (`missingno` Visuals, MAR Diagnosis by Year & Income Tier, 5-Strategy Imputation Benchmark with `15%` Holdout Validation, Role of `StandardScaler` in `KNNImputer`, and Before-vs-After Distribution Plots), plus TA "What-If" oral exam Q&A.
7. [06_code_explained_step5_statistics_and_visualizations.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/06_code_explained_step5_statistics_and_visualizations.md)
   - Complete cell-by-cell and line-by-line guide to **Section 4 of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb)** (Descriptive & Shapiro-Wilk Normality Audit, Multi-Level Spearman/Pearson Correlations & Imputation Sensitivity Checks, Kruskal-Wallis & Mann-Whitney Hypothesis Tests, Plain-Language Findings with Limitations, and Charts 1–5), plus TA "What-If" oral exam Q&A.
8. [07_code_explained_step6_ethics_audit.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/07_code_explained_step6_ethics_audit.md)
   - Complete cell-by-cell and line-by-line guide to **Section 5 of [notebook.ipynb](file:///Users/macbookpro/Desktop/DataSciencePRoject/public-health-environment/notebook.ipynb)** (Quantitative Subgroup Bias Audit using `*_was_imputed` flags, Conflict-State Synthesis Check, and the 4 Column-Group-Decision Ethics Pillars), plus TA "What-If" oral exam Q&A.
9. [08_report_presentation_and_oral_defense_blueprint.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/08_report_presentation_and_oral_defense_blueprint.md)
   - Your team's **8–10 Page Report Writing Blueprint** (page budgets, verified numbers + limitations, chart placements, AI-Use Log & Contribution appendices), **12-Minute Live Presentation + Demo Script**, and **15-Mark TA Oral Defense Study Sheet**.
10. [09_final_22_point_submission_checklist.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/09_final_22_point_submission_checklist.md)
   - Item-by-item verification of all **22 checkboxes** from **Section 9 ("Before you submit", Page 4)** of the guidelines.
11. `report_builder/` — Automated 8–10 Page PDF Report Layout & Compiler:
   - [team_report_sections.md](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/report_builder/team_report_sections.md) — Editable file where each teammate writes their own prose (obeying Section 5's ban on submitting AI-written report text as your own).
   - [compile_report_pdf.py](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/report_builder/compile_report_pdf.py) — Compiles your prose + all 7 extracted figures + all 9 tables + Appendices A & B into `public-health-environment/report.pdf` while enforcing the 8–10 page main-body rule.
   - [report_scaffold_preview.pdf](file:///Users/macbookpro/Desktop/DataSciencePRoject/doc/report_builder/report_scaffold_preview.pdf) — Ready-to-view 9-page main report + 1-page Appendices PDF layout preview.

*(As we build `notebook.ipynb` in upcoming steps — Cleaning, Merging, Imputation, Statistics, Charts, and Ethics — a matching numbered guide `03_...`, `04_...`, etc. will be added here for every code section!)*
