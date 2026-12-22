"""Build the offline HTML dashboard from SQL-exported data."""
import csv,json
from collections import defaultdict
from pathlib import Path
root=Path(__file__).resolve().parents[1]
groups=defaultdict(lambda:[0]*6)
for r in csv.DictReader((root/'data/plant_metrics.csv').open()):
    k=(r['month'],r['unit'])
    for i,c in enumerate(['on_spec_t','gross_t','energy_gj','cost_inr','partial_co2_t','downtime_hr']):
        groups[k][i]+=float(r[c])
data=[{'month':m,'unit':u,'v':[round(x,6) for x in v]} for (m,u),v in sorted(groups.items())]
template=(root/'dashboard/template.html').read_text()
(root/'dashboard/index.html').write_text(template.replace('/* DATA */[]',json.dumps(data,separators=(',',':'))))
print('Dashboard built:',len(data),'monthly-unit groups')
