# Chemical Plant Energy, Utility Cost & Carbon Analysis

A simulated operations analytics portfolio project connecting chemical engineering, SQL, Excel and business intelligence.

**Business question:** Where should an operations team investigate energy intensity, utility expenditure and partial carbon emissions while protecting production quality?

**Data:** 1,460 synthetic daily observations, covering 365 days across three independent production areas and common utility overhead. No real company data or measured savings are claimed.

![Dashboard summary](dashboard/summary.png)

## Key results (simulated)

| Metric | Result |
|---|---:|
| On-spec production | 78,094.63 t |
| Energy | 148,244.00 GJ |
| Energy intensity | 1.898 GJ/t |
| Utility cost | ₹1,463.84 lakh |
| Partial CO₂, electricity + gas | 5,848.99 t |
| On-spec rate | 95.78% |

Distillation has the highest unit intensity and cost; Dryer has the largest partial CO₂ estimate. There are 28 high-intensity line-days worth investigating against their respective line baselines. An illustrative 5% reduction in steam spend equals ₹31.25 lakh at unchanged tariffs; this is not a forecast or achieved saving.

## Explore the work

- [Excel workbook](excel/Plant_Energy_Analysis.xlsx) — data, assumptions, formula-based KPIs and unit/month comparisons.
- [Interactive browser dashboard](dashboard/index.html) — download and open the HTML file locally; filters work offline.
- [SQL analysis](sql/analysis.sql) — eight queries covering data quality, KPIs, area and monthly comparisons, a screening threshold and a scenario.
- [SQL results](analysis/) — reproducible CSVs exported by executing the queries.
- [Raw dataset](data/plant_operations.csv) and [calculated metrics](data/plant_metrics.csv).
- [Case study](docs/CASE_STUDY.md) and [methodology](docs/METHODOLOGY.md).
- [Power BI build guide](power-bi/BUILD_GUIDE.md) and [DAX measures](power-bi/measures.dax). Native PBIX is not included; the browser dashboard is ready to use.

## Reproduce the analysis

Python 3 is sufficient; no third-party package is needed for the SQL or dashboard.

```sh
python scripts/generate_data.py
python scripts/run_analysis.py
python scripts/build_dashboard.py
```

The second command loads and validates the CSV in an in-memory SQLite database, executes the SQL and exports results. The third makes the standalone HTML dashboard. Open the Excel workbook to inspect equivalent formulas.

## Engineering and business scope

The three production areas represent independent hypothetical output streams, not successive stages of one manufacturing flow. Common utility overhead is separately metered. Utility tariffs and steam conversion/emission assumptions are illustrative. Partial CO₂ excludes purchased steam emissions and other sources; this is not a comprehensive carbon footprint. Recommendations are investigation priorities, contingent on process safety and product quality. AI assistance was used to prepare the example project; reproducible source files are supplied for review and learning.
