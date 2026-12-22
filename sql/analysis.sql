-- 1. Verify row count and date coverage.
SELECT COUNT(*) AS records, MIN(date) AS first_day, MAX(date) AS last_day FROM operations;

-- 2. Check completeness by unit (each must have 365 dates).
SELECT unit, COUNT(*) AS records, COUNT(DISTINCT date) AS days FROM operations GROUP BY unit;

-- 3. Whole-site totals: three independent product lines plus common utility overhead.
SELECT SUM(on_spec_t) AS output_t, SUM(energy_gj) AS energy_gj,
       SUM(energy_gj)/NULLIF(SUM(on_spec_t),0) AS intensity_gj_t,
       SUM(cost_inr) AS cost_inr, SUM(partial_co2_t) AS partial_co2_t,
       SUM(on_spec_t)/NULLIF(SUM(gross_t),0) AS on_spec_rate,
       SUM(downtime_hr) AS line_downtime_hr FROM metrics;

-- 4. Compare production areas. Utilities have no output: intensity is NULL.
SELECT unit, SUM(on_spec_t) AS output_t, SUM(energy_gj) AS energy_gj,
       SUM(energy_gj)/NULLIF(SUM(on_spec_t),0) AS intensity_gj_t,
       SUM(cost_inr) AS cost_inr, SUM(cost_inr)/NULLIF(SUM(on_spec_t),0) AS cost_per_t,
       SUM(partial_co2_t) AS partial_co2_t,
       SUM(on_spec_t)/NULLIF(SUM(gross_t),0) AS on_spec_rate,
       SUM(downtime_hr) AS downtime_hr
FROM metrics GROUP BY unit ORDER BY cost_inr DESC;

-- 5. Monthly trends: ratio of sums, not the average of daily ratios.
SELECT month, SUM(on_spec_t) AS output_t, SUM(energy_gj) AS energy_gj,
       SUM(energy_gj)/NULLIF(SUM(on_spec_t),0) AS intensity_gj_t,
       SUM(cost_inr) AS cost_inr, SUM(partial_co2_t) AS partial_co2_t
FROM metrics GROUP BY month ORDER BY month;

-- 6. Utility cost mix.
SELECT SUM(electricity_kwh*8.2) AS electricity_cost,
       SUM(steam_t*1800) AS steam_cost,
       SUM(natural_gas_gj*950) AS gas_cost,
       SUM(cooling_water_m3*22) AS water_cost FROM operations;

-- 7. Within-unit screening: compare high-intensity days to the same unit's baseline.
WITH baseline AS (
 SELECT unit, SUM(energy_gj)/SUM(on_spec_t) AS baseline_gj_t
 FROM metrics WHERE unit <> 'Utilities' GROUP BY unit
)
SELECT m.date, m.unit, ROUND(m.energy_gj/m.on_spec_t,3) AS intensity_gj_t,
       ROUND(b.baseline_gj_t,3) AS baseline_gj_t, m.downtime_hr
FROM metrics m JOIN baseline b ON m.unit=b.unit
WHERE m.on_spec_t>0 AND m.energy_gj/m.on_spec_t > 1.15*b.baseline_gj_t
ORDER BY m.energy_gj/m.on_spec_t/b.baseline_gj_t DESC;

-- 8. Illustrative scenario, not forecast: 5% lower purchased steam spend.
SELECT SUM(steam_t)*1800*0.05 AS scenario_cost_avoidance_inr FROM operations;
