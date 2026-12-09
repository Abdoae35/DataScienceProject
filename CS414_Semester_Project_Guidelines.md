**F A C U L T Y O F C O M P U T E R S & I N F O R M A T I O N — T A N T A U N I V E R S I T Y · C O M P U T E R S C I E N C E D E P A R T M E N T** 

# **CS414 Introduction to Data Science — Semester Project Guidelines** 

Academic year 2026–2027. Read this in full **before** choosing a topic — every requirement here is marked. 



**T EA M S IZ E T O O L S MA RK E D O UT O F 5 – 7 Python 3 100** students per team Jupyter or Google Colab 80 team · 20 individual 

## **1  Project overview** 

Working in teams of 5 to 7, you will choose a real-world problem, integrate data from multiple sources or facets, and carry one research question through the full data science process: data retrieval, cleaning, missing-value imputation, exploratory data analysis, basic statistics, visualization and ethical evaluation. 

**ON E SU B M IS SI ON** 

Everything is handed in **once** : the live presentation, the final report and the project folder. The submission period **opens on 12 December 2026** , and a detailed timetable giving each team its presentation slot and the exact deadline for the written work will be published to you before that date. 

## **2  Data requirements** 

#### **M A N D A TOR Y — TH IS ON E D ISQ U A L IF I ES A P R O JE C T** 

Projects based on a **single CSV file are not accepted** . Combine at least **two distinct data sources** (for example a CSV plus data from a REST API or JSON endpoint) **or** at least **two facets** covered in the labs (tabular data with text, server logs, NetworkX graphs, or Pillow image arrays). 

|Real, messy data|Pre-cleaned toy datasets (Iris, preprocessed Titanic) are**prohibited**. The data must need genuine<br>programmatic cleaning and contain real missing values.|
|---|---|
|Volume|At least several thousand rows, or an equivalent volume of text, logs, network edges or images. Very large<br>sources may be sampled**with a fixed seed**— document the sampling.|
|Provenance|Data must be public and licensed for academic use (Kaggle, UCI, World Bank, government portals, public<br>APIs). List links and licences in the README.|
|APIs|Request data**per location, date range or batch**— never per row — and**save the responses locally**so the<br>notebook re-runs without repeated calls.|



## **3  Required pipeline, and the minimum for every team** 

**1. Research goal and data gathering** — a specific, testable question; programmatic retrieval with `pandas` , `requests` , `json` or `sqlite3` ; provenance notes; programmatic merging. 

**2. Cleaning** — never edit raw files manually. Build a reproducible pipeline: data types, string standardization, duplicates, dates and regex, outliers. 

**3. Missing values** — visualize missingness (for example with `missingno` ); compare imputation strategies (deletion, `SimpleImputer` , `KNNImputer` ); justify your choice and show its effect on the distributions. 

**4. EDA, statistics and visualization** — descriptive summaries, correlations (Pearson or Spearman) or hypothesis tests from `scipy.stats` , and honest Matplotlib or Seaborn charts that answer the research question. 

**1 / 4** 

CS414 Introduction to Data Science  ·  Semester Project Guidelines 

**5. Ethics** — evaluate privacy, consent and bias risks _specific to your dataset_ , including bias your own cleaning and imputation decisions introduced. Name the column, the group and the decision; general statements score in the lowest band. 

**M IN I M UM FOR E V ER Y T E AM** 

- Two sources or facets **merged programmatically** , with a short data-audit table (rows, columns, types, missing counts) **before and after** cleaning. 

- At least **two imputation methods compared** on one variable with real missing values, plus a before-andafter distribution plot. 

- At least **one correlation analysis or hypothesis test** , interpreted in plain language. 

- At least **four visualizations** that address the research question. 

## **4  Approved project tracks** 

Choose one of the eight tracks below, or propose your own topic to the instructor or TA for approval; it must satisfy sections 2 and 3. 

|**Track**|**Data sources / facets**|**Cleaning, imputation & analysis**|
|---|---|---|
|**1. E-commerce sales &**<br>**exchange rates**|**A · CSV**Kaggle Olist, or UCI Online Retail. **B · API**<br>A free historical exchange-rate API such as<br>Frankfurter, and/or REST Countries.|Clean categories and timestamps; impute missing weights<br>(Olist) or customer IDs (Online Retail); convert prices to one<br>currency using**each transaction date's rate**; analyse regional<br>patterns.|
|**2. Weather & traffic**<br>**accidents / flight delays**|**A · CSV**US Accidents or Flight Delays (20k+ rows,<br>limited to about 5–10 cities or airports). **B · API**<br>Open-Meteo hourly weather for those locations.|Align timestamps and coordinates; compare`KNNImputer`<br>against`SimpleImputer`on real missing weather columns;<br>test weather against delay or severity.|
|**3. Rental listings & review**<br>**text**|**A · table**Inside Airbnb listings for one city. **B ·**<br>**text**The same city's reviews, linked by listing ID.|Standardize price strings and neighbourhoods; impute<br>missing ratings; use regex and tokenization for complaint-<br>keyword counts on a review sample; merge with the ratings.|
|**4. Movie box office &**<br>**collaboration graph**|**A · CSV**TMDB 5000 Movies. **B · JSON + NetworkX**<br>Cast and crew parsed into a co-starring network<br>(top-billed cast only).|Treat zero budgets and revenues as missing, and impute<br>them; compute degree centrality; merge into pandas and<br>test its link to revenue.|
|**5. Web server logs &**<br>**traffic geography**|**A · logs**Raw Apache or NASA HTTP access logs. **B**<br>**· CSV**An offline IP-to-country CSV, or a country-<br>code domain mapping for hostname logs (live per-<br>IP APIs are rate-limited: small samples only).|Parse lines with regex; handle missing byte sizes logged as`-`;<br>merge with country data; visualize peak traffic and the<br>origins of 404 and 500 errors.|
|**6. Tech job market &**<br>**economy**|**A · table + text**Tech job postings with salary text<br>and descriptions. **B · CSV / API**World Bank GDP<br>per capita (PPP) and PPP or price-level indicators.|Extract salary bounds with regex; impute missing salaries by<br>seniority; count skills in the descriptions; compare salaries<br>across countries.|
|**7. Fashion catalogue &**<br>**image features**|**A · CSV**Fashion Product Images catalogue. **B ·**<br>**images**Thumbnails via Pillow and NumPy<br>(random sample of at most about 5,000).|Clean labels and missing years; extract mean RGB, brightness<br>and aspect ratio; test links to category, season or price.|
|**8. Public health &**<br>**environment**|**A · CSV**WHO Life Expectancy (about 2,900 rows<br>accepted for this track). **B · API**World Bank<br>PM2.5 and urbanization indicators.|Harmonize country names before merging; compare<br>`SimpleImputer`against`KNNImputer`on healthcare<br>expenditure; test health drivers.|



## **5  AI and tool usage** 

### **Allowed** 

- Explaining concepts and error messages 

- Suggesting or debugging code that you then test and understand 

### **Not allowed** 

- Submitting AI-written report text as your own 

- Submitting code you cannot explain 

- Accepting AI-chosen methods or results without checking them on your data 

**2 / 4** 

CS414 Introduction to Data Science  ·  Semester Project Guidelines 

**You must record:** mark AI-assisted code with a comment such as `# AI-assisted` , and add a short **AI-Use Log** to the report — the tool, the task, what you changed, and how you verified it. Every student must be able to explain **every line** of the submitted code orally. 

## **6  Deliverables and submission** 

|**Deliverable**|**When**|**Details**|
|---|---|---|
|**Final presentation**|slot set by the<br>timetable|**12 minutes**— research question, integration, cleaning and imputation, findings,<br>ethics, and a short notebook demo — plus**7 minutes of questions**. Every<br>member presents and answers at least one question about the code and<br>methodology.|
|**Final report**|from 12 Dec 2026|**8 to 10 pages**(PDF), plus appendices: the AI-Use Log and a short note on each<br>member's contribution.|
|**Project folder**|from 12 Dec 2026|A single ZIP with the fully reproducible notebook, a`README.md`(description,<br>sources and licences, how to run it),`requirements.txt`, and the data or a script<br>that fetches it.|
|**Peer evaluation**|from 12 Dec 2026|Confidential, submitted individually by each student.|



All four are due in the same submission period, which opens on **12 December 2026** . Watch for the timetable announcement for your team's presentation slot and the exact closing date. 

|`project-name/`<br>||
|---|---|
|`README.md`<br>|`description, sources and licences, how to run it`<br>|
|`requirements.txt`|`package versions`|
|`notebook.ipynb`<br>|`the analysis`<br>|
|`report.pdf`<br>|`the final report`<br>|
|`data/raw/`<br>|`the data exactly as fetched, never edited`<br>|
|`data/processed/`|`what your pipeline produces`|



## **7  Evaluation rubric** 

Marked out of **100** , then scaled to the 10% weight — for example 80/100 becomes 8% of the final grade. 

### **Team criteria — 80 marks** 

|**Criterion**|**Marks**|**Excellent**|**Adequate**|**Weak**|
|---|---|---|---|---|
|Problem & multi-source<br>integration|10|Clear, testable question; sources<br>smoothly integrated and documented|Reasonable question; minor<br>documentation gaps|Vague question; single or toy<br>dataset, or improper merge|
|Cleaning & missing<br>values|20|Thorough programmatic cleaning;<br>missingness visualized; two methods<br>compared; impact verified and<br>justified|Main errors cleaned; imputation<br>applied but not fully compared or<br>justified|Manual edits; missing values<br>ignored or dropped blindly|
|Statistics & visualization|20|Accurate, well-interpreted statistics;<br>clear charts answering the question|Mostly correct; basic charts;<br>limited interpretation|Incorrect claims; unlabelled or<br>misleading charts|
|Reproducibility & code<br>quality|10|Runs top to bottom; relative paths;<br>fixed seeds; clear code; full README<br>and requirements|Runs with minor fixes; basic<br>documentation|Fails to run; hardcoded paths;<br>disorganized|
|Ethics|10|Specific and insightful, tied to this<br>dataset and to your own cleaning<br>decisions|General but somewhat relevant|Generic or missing|
|Report & AI-Use Log|5|Well structured; complete and honest<br>AI disclosure|Understandable; minor gaps|Poorly organized; AI use not<br>disclosed|
|Presentation & demo|5|Clear, on time, working demo; all<br>members present|Minor gaps in flow or timing|Unclear; demo fails; members do<br>not present|



**3 / 4** 

CS414 Introduction to Data Science  ·  Semester Project Guidelines 

### **Individual marks — 20 marks** 

|**Component**|**Marks**|**How it is marked, per student**|
|---|---|---|
|Oral understanding|15|In the final question period the TA asks each student to (1) explain their own part, (2) explain a<br>notebook cell or decision chosen by the TA, and (3) answer a "what if" question.**5 marks each.**|
|Verified contribution|5|The individual contribution note in the report, confirmed by the confidential peer evaluation.|



**U N D ER S TA N D IN G R UL E** A student who scores **below 6 out of 15** in oral understanding cannot receive more than **60/100** for the project, regardless of the team's mark. 

## **8  Important notes** 

**1. Run all.** Before submitting, run the notebook from a clean state: in Jupyter choose _Kernel → Restart Kernel and Run All Cells_ ; in Colab choose _Runtime → Restart session and run all_ . Every cell must run without errors, or marks are lost. 

**2. Relative paths only.** No hardcoded paths such as `C:\Users\...` . Keep the notebook and `data/` in the same folder and read from `data/raw/` . 

**3. Fixed random seeds** for any sampling, splitting or stochastic imputation. 

**4. No manual edits to raw data.** Every change must be made by code in the notebook. 

**5. Submitting work you cannot explain** may be treated as an academic integrity issue. 

#### **I F YO U WOR K IN G OO GL E COL A B** 

Do **not** mount Google Drive and read from a personal path such as 

`/content/drive/MyDrive/my_project/data.csv` — that is an absolute path on _your_ account, so it fails for the grader exactly as `C:\Users\...` does. Upload your `data/` folder into the Colab session instead, so the relative paths work. When you finish, use _File → Download .ipynb_ and put that file in your project folder. If an API needs a key, read it from an environment variable rather than typing it into a cell you hand in. 

## **9  Before you submit** 

Go through this list as a team. Most lost marks are on it. 

- **DATA NOTEBOOK** ☐ Two sources or facets, actually merged in code ☐ Restart and run all completes with no errors ☐ No pre-cleaned toy dataset ☐ No absolute paths, and no Google Drive mount ☐ Volume meets section 2, and any sampling is documented with a ☐ Seeds set wherever anything is random fixed seed ☐ Data-audit table before _and_ after cleaning 

- ☐ Links and licences listed in the `README.md` ☐ Two imputation methods compared, with a before/after 

- ☐ API responses saved locally; raw data unedited distribution plot ☐ At least one correlation or test, interpreted in plain language ☐ At least four charts, each with labelled axes and units 

- **REPORT SUBMISSION & PRESENTATION** ☐ 8 to 10 pages ☐ ZIP contains notebook, README, requirements and data ☐ Each finding carries a number and a limitation ☐ No API keys left in the notebook ☐ Ethics names specific columns, groups and decisions ☐ Peer evaluation submitted by each student ☐ AI-Use Log appendix ☐ Presentation fits 12 minutes, rehearsed end to end ☐ Contribution note for every member ☐ Every member presents and can explain any line of the code 

**4 / 4** 

CS414 Introduction to Data Science  ·  Semester Project Guidelines 

