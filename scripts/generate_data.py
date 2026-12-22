"""Generate a reproducible, fictional operating dataset. Python standard library only."""
import csv, math, random
from pathlib import Path
from datetime import date,timedelta

ROOT=Path(__file__).resolve().parents[1]
rng=random.Random(42)
fields=['date','unit','gross_t','on_spec_t','downtime_hr','electricity_kwh','steam_t','natural_gas_gj','cooling_water_m3']
# Three independent example product lines, not stages of a single flow.
units={
 'Reactor':(85,0.95,45,0.25,0.18,2.8),
 'Distillation':(78,0.97,65,0.75,0.08,5.5),
 'Dryer':(72,0.96,85,0.25,0.90,1.3)
}
rows=[]
for day in range(365):
    d=(date(2025,1,1)+timedelta(days=day)).isoformat()
    for unit,(capacity,yield0,elec,steam,gas,cooling) in units.items():
        downtime=round(min(12,rng.gammavariate(1.4,0.6)+(rng.uniform(2,5) if rng.random()<0.04 else 0)),2)
        gross=round(max(1,capacity*rng.uniform(0.88,1.10)*(1-downtime/24)),2)
        good=round(gross*max(0.85,min(0.995,yield0+rng.gauss(0,0.007)-0.002*downtime)),2)
        ineff=1+0.10*math.sin(day*2*math.pi/365)+0.025*downtime+rng.uniform(-0.06,0.06)
        e=round(elec*gross*ineff+150,2)
        s=round(steam*gross*ineff,3)
        g=round(gas*gross*ineff,3)
        w=round(cooling*gross*rng.uniform(.9,1.1),2)
        rows.append([d,unit,gross,good,downtime,e,s,g,w])
    # Purchased energy for common facilities, distinct from separately metered line loads.
    rows.append([d,'Utilities',0,0,0,round(rng.uniform(700,1000),2),0,round(rng.uniform(2,5),3),round(rng.uniform(20,35),2)])
with (ROOT/'data/plant_operations.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(fields);w.writerows(rows)
print(f'Generated {len(rows)} synthetic unit-day records.')
