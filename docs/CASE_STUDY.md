# Chemical Plant Energy, Utility Cost & Carbon Analysis
## Executive summary

This portfolio case study explores energy use, utility costs, operating performance and partial emissions in a fictional chemical manufacturing facility. The dataset has 1,460 simulated unit-day observations from January–December 2025.

| KPI | Site total (simulated) |
|---|---:|
| On-spec output | 78,094.63 t |
| Energy | 148,244.00 GJ |
| Energy intensity | 1.898 GJ/t |
| Utility cost | ₹1,463.84 lakh |
| Partial CO₂ (electricity + natural gas only) | 5,848.99 t |
| Weighted on-spec rate | 95.78% |
| Total recorded line downtime | 1,062.07 hours |

## Findings
- Distillation has the highest annual energy intensity (2.517 GJ/t) and annual utility cost (₹580.46 lakh). It is a priority for further investigation, not proof of inefficiency: its operating duty differs from other areas.
- Dryer has the highest partial CO₂ estimate (2,843.57 t), reflecting its simulated natural-gas use.
- Reactor has lower intensity (1.120 GJ/t); its on-spec rate, 94.74%, leaves questions about yield-related losses.
- SQL identifies 28 daily line observations above 115% of their own annual intensity. Review throughput, downtime and product conditions first.
- A hypothetical 5% reduction in purchased steam spend corresponds to ₹31.25 lakh per year at constant tariffs. It is a scenario, not an achieved or predicted saving.

## Recommendations
| Investigation | Measure to track |
|---|---|
| Examine distillation steam consumption and heat recovery opportunities under engineering review | Steam tonnes/on-spec tonne |
| Review dryer heat-loss and inlet-moisture data | Gas GJ/on-spec tonne |
| Examine reactor off-spec days using quality and feed records | On-spec rate |
| Compare high-intensity days with normal days of the same product and area | GJ/on-spec tonne and downtime |
| Test a feasible steam improvement using a matched baseline and approved trial | Verified steam and cost reduction |

## Limitations
Every record and tariff is simulated. No actual optimization was implemented, and no savings or carbon reductions were verified. Energy intensity across different duties is not a causal efficiency comparison. The emissions estimate is partial and excludes purchased steam. See [Methodology](METHODOLOGY.md) for assumptions and formulas.
