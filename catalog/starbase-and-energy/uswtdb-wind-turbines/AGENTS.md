# AGENTS.md — USGS U.S. Wind Turbine Database (USWTDB) — Cameron County & Border Wind Corridor

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/uswtdb-wind-turbines/uswtdb-wind-turbines.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/uswtdb-wind-turbines/collection.json`
- **Upstream Source:** https://energy.usgs.gov/uswtdb/

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

Turbine dimensions (`t_hh` hub height, `t_rd` rotor diameter, `t_ttlh` total tip height) are in **meters**; individual turbine capacity (`t_cap`) is in **kilowatts (kW)**; project capacity (`p_cap`) is in **megawatts (MW)**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "case_id", "faa_ors", "faa_asn", "usgs_pr_id", "eia_id"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/uswtdb-wind-turbines/uswtdb-wind-turbines.parquet')
LIMIT 10;
```
