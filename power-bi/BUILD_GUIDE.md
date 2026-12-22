# Power BI Desktop: dashboard build

1. Open Power BI Desktop on Windows, choose Get Data → Text/CSV, and select `data/plant_metrics.csv`. Name the table **PlantMetrics**.
2. Confirm `date` is Date; `unit` and `month` are Text; all measures' source quantities are Decimal Number.
3. Use Modeling → New measure to enter each DAX measure in [measures.dax](measures.dax), one at a time.
4. Add card visuals: On-spec Tonnes, Energy GJ, Energy Intensity, Utility Cost Lakh, Partial CO2 Tonnes and On-spec Rate.
5. Add charts: bar chart with unit and Energy Intensity; bar chart with unit and Utility Cost Lakh; line chart with month and Energy Intensity; table of units with all KPIs.
6. Add slicers for unit and month; use a muted green/teal theme. Format numbers to 1–2 decimals, on-spec rate as %, cost as ₹ lakh. Title the carbon KPI “Partial CO₂ (t): electricity + gas”.
7. Clear filters and validate: output 78,094.63 t; energy 148,244.00 GJ; intensity 1.8983 GJ/t; cost ₹1,463.84 lakh; partial CO₂ 5,848.99 t; on-spec rate 95.78%. Filter Utilities: energy and cost remain, but intensity and on-spec rate are blank.
8. Save to `power-bi/Chemical_Plant_Dashboard.pbix` and commit after testing.

See the independent [browser dashboard](../dashboard/index.html) for layout inspiration; it is functional offline but is **not** a PBIX. Power BI Desktop is required to complete the native report.
