"""Load CSV, execute every SQL query, export reproducible results. No dependencies."""
import csv,sqlite3,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
con=sqlite3.connect(':memory:')
con.executescript((ROOT/'sql/schema.sql').read_text())
with (ROOT/'data/plant_operations.csv').open() as f:
    rows=list(csv.DictReader(f))
con.executemany('INSERT INTO operations VALUES (?,?,?,?,?,?,?,?,?)', [tuple(r.values()) for r in rows])
assert len(rows)==1460
assert con.execute('SELECT COUNT(DISTINCT date) FROM operations').fetchone()[0]==365
assert con.execute('SELECT COUNT(*) FROM operations WHERE on_spec_t>gross_t OR downtime_hr>24').fetchone()[0]==0
queries=(ROOT/'sql/analysis.sql').read_text().split(';')
names=['record_check','unit_check','overall_kpis','unit_summary','monthly_summary','cost_mix','high_intensity_days','steam_scenario']
all_results={}
for name,q in zip(names,[q for q in queries if q.strip() and 'SELECT' in q]):
    cur=con.execute(q)
    cols=[c[0] for c in cur.description]; data=cur.fetchall()
    all_results[name]=[dict(zip(cols,row)) for row in data]
    with (ROOT/'analysis'/f'{name}.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(cols); w.writerows(data)
cur=con.execute('SELECT * FROM metrics ORDER BY date,unit')
cols=[c[0] for c in cur.description]
with (ROOT/'data/plant_metrics.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(cols);w.writerows(cur.fetchall())
with (ROOT/'analysis/results.json').open('w') as f: json.dump(all_results,f,indent=2)
print('Validated 1,460 rows and executed',len(all_results),'SQL analyses.')
print(json.dumps(all_results['overall_kpis'],indent=2))
