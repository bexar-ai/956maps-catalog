# AGENTS.md — Cameron County Thoroughfare Plan

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-thoroughfare-plan/cameron-thoroughfare-plan.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-thoroughfare-plan/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/C_2023_Thoroughfare_Approved_February_2024/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "NAME", "UPDTHF", "RoadType", "RdClass"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-thoroughfare-plan/cameron-thoroughfare-plan.parquet')
LIMIT 10;
```
