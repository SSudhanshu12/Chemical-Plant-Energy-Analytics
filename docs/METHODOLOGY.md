# Methodology and data dictionary

**Synthetic dataset.** 365 days in 2025 × 4 records per day: three independent hypothetical production areas (Reactor, Distillation, Dryer) and shared Utilities overhead. The areas produce separate product streams, so their on-spec tonnes can be added; they are not sequential stages of the same material. Utility overhead represents separate purchased loads, not unit-level loads counted again. There is no actual facility or identifiable customer.

| Input column | Meaning |
|---|---|
| date, unit | Unique daily area observation |
| gross_t | Gross output in metric tonnes |
| on_spec_t | Output meeting specification, metric tonnes |
| downtime_hr | Simulated line downtime; not site shutdown hours |
| electricity_kwh | Purchased electricity, kWh |
| steam_t | Purchased steam, tonnes |
| natural_gas_gj | Natural gas energy input, GJ |
| cooling_water_m3 | Purchased cooling-water volume, m³ |

All analysis uses the raw CSV; the metrics CSV adds the month and calculated columns.

## Calculations
- Energy (GJ) = electricity × 0.0036 + purchased steam × 2.75 + natural gas (GJ). The steam factor (GJ/tonne) is a simplified assumption; actual net enthalpy requires measured steam and return conditions.
- Utility cost (INR) = electricity × 8.20 + steam × 1,800 + gas × 950 + cooling water × 22.
- Partial CO₂ (t) = (electricity × 0.70 + gas × 56.1) ÷ 1,000. The factors are illustrative kg/kWh and kg/GJ. This deliberately excludes emissions associated with purchased steam, cooling water, process emissions and other sources. It is **not** a full carbon inventory.
- Weighted intensity = sum of energy ÷ sum of on-spec output; weighted on-spec rate = sum of on-spec output ÷ sum of gross output. Utilities alone have zero output; the ratios are undefined, not zero.
- Site totals include separately metered common overhead. Individual line metrics exclude it.
- Cost scenario = 5% of annual steam expense, holding price and quality constant. This is a sensitivity calculation, not forecast savings.
- High-intensity screening = daily energy/output above 115% of that area's annual weighted intensity. Variation was built into the simulation; the screen suggests questions to investigate rather than identifying causal drivers.

All tariffs, steam factors, and partial emission factors are assumptions for learning, not verified market rates or official inventory factors. Actual changes require process engineering, safety, product quality and measurement review.
