# AGENTS.md — USFWS Coastal Barrier Resources System (CBRS) — Boca Chica & South Padre Island

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-cbrs-units/usfws-cbrs-units.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-cbrs-units/collection.json`
- **Upstream Source:** https://www.fws.gov/program/coastal-barrier-resources-act

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "Unit", "Name", "Unit_Type", "Fast_Acres"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-cbrs-units/usfws-cbrs-units.parquet')
LIMIT 10;
```
