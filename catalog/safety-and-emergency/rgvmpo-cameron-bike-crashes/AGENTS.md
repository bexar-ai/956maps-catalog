# AGENTS.md — RGVMPO Cameron County Bicycle Crashes

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-cameron-bike-crashes/rgvmpo-cameron-bike-crashes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-cameron-bike-crashes/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Cameron_County_Bicycle_Crashes/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Crash_Year", "Crash_ID", "City", "Crash_Lati", "Crash_Long"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-cameron-bike-crashes/rgvmpo-cameron-bike-crashes.parquet')
LIMIT 10;
```
