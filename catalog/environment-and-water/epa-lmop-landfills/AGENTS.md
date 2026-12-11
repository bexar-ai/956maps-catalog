# AGENTS.md — EPA LMOP Municipal Solid Waste Landfills (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-lmop-landfills/epa-lmop-landfills.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-lmop-landfills/collection.json`
- **Upstream Source:** https://www.epa.gov/lmop

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "category", "ghgrp_id", "landfill_name", "county_state", "landfill_owner_org"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-lmop-landfills/epa-lmop-landfills.parquet')
LIMIT 10;
```
