CREATE TABLE operations (
    date TEXT NOT NULL,
    unit TEXT NOT NULL CHECK(unit IN ('Reactor','Distillation','Dryer','Utilities')),
    gross_t REAL NOT NULL CHECK(gross_t >= 0),
    on_spec_t REAL NOT NULL CHECK(on_spec_t BETWEEN 0 AND gross_t),
    downtime_hr REAL NOT NULL CHECK(downtime_hr BETWEEN 0 AND 24),
    electricity_kwh REAL NOT NULL CHECK(electricity_kwh >= 0),
    steam_t REAL NOT NULL CHECK(steam_t >= 0),
    natural_gas_gj REAL NOT NULL CHECK(natural_gas_gj >= 0),
    cooling_water_m3 REAL NOT NULL CHECK(cooling_water_m3 >= 0),
    PRIMARY KEY(date, unit)
);
-- All price and emission factors are hypothetical practice inputs.
CREATE VIEW metrics AS
SELECT *,
    substr(date,1,7) AS month,
    electricity_kwh*0.0036 + steam_t*2.75 + natural_gas_gj AS energy_gj,
    electricity_kwh*8.2 + steam_t*1800 + natural_gas_gj*950 + cooling_water_m3*22 AS cost_inr,
    (electricity_kwh*0.70 + natural_gas_gj*56.1)/1000 AS partial_co2_t
FROM operations;
