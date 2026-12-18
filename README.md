# 🐧 Palmer Penguins — Data Analysis Report

A full **Exploratory Data Analysis (EDA)** of the Palmer Penguins dataset, presented as an interactive multi-chapter HTML report with charts powered by **Apache ECharts 5**.

---

## 👩‍🎓 Student Details

| Field | Details |
|---|---|
| **Name** | Ashel Riya Veigas |
| **Roll No** | 26250120 |
| **Branch** | MCA |
| **Year** | 1st Year |
| **College** | St Aloysius (Deemed to be University) |
| **Date** | 19/12/2026 |

---

## 📌 Project Overview

| Field | Details |
|---|---|
| **Title** | Palmer Penguins — Data Analysis Report |
| **Data Source** | Kaggle |
| **Dataset Link** | [kaggle.com/datasets/malanep/palmer-penguine](https://www.kaggle.com/datasets/malanep/palmer-penguine) |
| **Tools Used** | Python · pandas · numpy · Apache ECharts 5 |
| **Report Format** | Single-file interactive HTML dashboard |

The **Palmer Penguins** dataset was collected at **Palmer Station, Antarctica** as part of the Long Term Ecological Research (LTER) program. It records morphological and biological measurements for **344 individual penguins** from three species — *Adelie*, *Chinstrap*, and *Gentoo* — observed across three islands (*Biscoe, Dream, Torgersen*) during three breeding seasons: **2007–08, 2008–09, and 2009–10**.

---

## 📊 Key Performance Indicators (KPIs)

| KPI | Value |
|---|---|
| Total Records | 344 |
| Species | 3 (Adelie · Chinstrap · Gentoo) |
| Islands | 3 (Biscoe · Dream · Torgersen) |
| Total Columns | 19 |
| Top Correlation (r) | 0.87 — Flipper Length ↔ Body Mass |
| Missing Data (key cols) | < 1% |
| Max Avg Body Mass | 5,076 g (Gentoo) |
| Gentoo heavier than others | ~37% |

---

## 🗂️ Project Structure

```
IBM PROJECT FINAL/
│
├── penguin_report.html       # Main interactive report (open in browser)
├── Penguindata.csv           # Raw Palmer Penguins dataset
│
├── penguin_analysis.py       # Core EDA analysis script
├── cleaning_audit.py         # Data cleaning & audit script
├── correlation_data.py       # Pearson correlation computation
├── distribution_data.py      # Distribution statistics script
│
├── analysis_results.json     # Output: analysis results
├── cleaning_results.json     # Output: cleaning audit results
└── distribution_data.json    # Output: distribution data
```

---

## 📖 Report Chapters

The HTML report is structured as a **9-chapter data story**, navigable via the left panel:

| # | Chapter | Description |
|---|---|---|
| 0 | **About the Data** | Dataset overview, 19-column dictionary, and a preview of the first 20 rows |
| 1 | **Data Distribution** | Histograms and boxplots for all 6 numerical columns; frequency charts for all categorical columns |
| 2 | **Data Cleaning** | Full 7-check audit — duplicates, dirty values, missing data, outliers, encoding, consistency, date format |
| 3 | **Data Correlation** | Pearson correlation heatmap + ranked bar chart for all 15 pairwise column combinations |
| 4 | **Body Mass** | Species-level body mass comparison with boxplots and summary statistics |
| 5 | **Scatter Analysis** | Scatter plots of key variable pairs, colour-coded by species |
| 6 | **Sex Comparison** | Male vs Female measurements across all three species |
| 7 | **Islands** | Island-level species distribution and morphological breakdown |
| 8 | **Key Findings** | Summary of the most important analytical takeaways |

---

## 🔍 Key Findings

- **Flipper Length ↔ Body Mass** is the strongest correlation in the dataset (r = 0.871) — heavier penguins have significantly longer flippers.
- **Culmen Length** is bimodal — two peaks reveal the species mix in the population.
- **Flipper Length** is trimodal — three distinct clusters directly reflect the three species.
- **Body Mass** is right-skewed (skew = 0.47), driven by the heavier Gentoo population.
- **Gentoo** penguins are ~37% heavier than Adelie and Chinstrap (avg 5,076 g vs ~3,700 g).
- **Chinstrap** penguins are found exclusively on **Dream Island**.
- **Gentoo** penguins are found exclusively on **Biscoe Island**.
- **Culmen Depth** negatively correlates with Flipper Length (r = −0.584) — shallower bills on larger birds (Gentoo effect).
- Males are heavier than females across all three species.
- Dataset is 99%+ complete — only 1 dirty value found and fixed (a `"."` in the Sex column).

---

## 🧹 Data Cleaning Summary

| Check | Result |
|---|---|
| Duplicate Rows | ✅ None found |
| Dirty / Invalid Values | 🔧 1 fixed — `"."` in Sex column → converted to `NaN` |
| Missing Values | ⚠️ Retained as NaN (< 1% for key measurement cols) |
| Outliers (IQR method) | ✅ None detected |
| Encoding / BOM | ✅ Handled via `encoding='utf-8-sig'` at load time |
| Categorical Consistency | ✅ All values consistent, no mixed-case variants |
| Date Format | ✅ All 344 dates parseable (`%m/%d/%y`) |

---

## 🛠️ How to Run

### View the Report
Simply open `penguin_report.html` in any modern web browser — no server or installation required.

```bash
# Windows
start penguin_report.html

# macOS
open penguin_report.html

# Linux
xdg-open penguin_report.html
```

### Re-run the Analysis Scripts

Requires Python 3.8+ with `pandas` and `numpy` installed.

```bash
# Install dependencies
pip install pandas numpy

# Run the full analysis
python penguin_analysis.py

# Run data cleaning audit
python cleaning_audit.py

# Compute correlation data
python correlation_data.py

# Compute distribution statistics
python distribution_data.py
```

---

## 📦 Dependencies

| Dependency | Purpose | Version |
|---|---|---|
| Python | Runtime for analysis scripts | 3.8+ |
| pandas | Data loading, cleaning, analysis | Any recent |
| numpy | Numerical operations, correlation | Any recent |
| Apache ECharts | Interactive charts in the HTML report | 5.4.3 (CDN) |

> The HTML report loads ECharts from a CDN (`cdn.jsdelivr.net`). An internet connection is required to view the charts when opening the report file directly.

---

## 📁 Dataset

- **Source:** [Kaggle — Palmer Penguins](https://www.kaggle.com/datasets/malanep/palmer-penguine)
- **Original research:** Dr. Kristen Gorman, Palmer Station LTER, Antarctica
- **Records:** 344 rows × 19 columns
- **Species:** Adelie (152), Gentoo (124), Chinstrap (68)
- **Islands:** Biscoe (168), Dream (124), Torgersen (52)
- **Years:** 2007–08, 2008–09, 2009–10

---

## 📄 License

This project is submitted as an academic assignment. The Palmer Penguins dataset is publicly available on Kaggle and is credited to the Palmer Station LTER program and Dr. Kristen Gorman.

---

*Made with IBM Bob · St Aloysius (Deemed to be University) · MCA 1st Year · 2026*
