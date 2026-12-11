# AGENTS.md — TCEQ Industrial & Municipal Wastewater Permits (SpaceX Starbase, Rio Grande LNG & WWTPs)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/tceq-wastewater-permits/tceq-wastewater-permits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/tceq-wastewater-permits/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Wastewater-Individual-Permits/7fq8-wig2

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "permit_number", "permit_program", "authorization_type", "permit_status", "start_date"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/tceq-wastewater-permits/tceq-wastewater-permits.parquet')
LIMIT 10;
```
