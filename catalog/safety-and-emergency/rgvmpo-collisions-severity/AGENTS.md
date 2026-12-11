# AGENTS.md — RGVMPO Traffic Collisions by Severity

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-collisions-severity/rgvmpo-collisions-severity.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-collisions-severity/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Collisions_by_Severity_RGVMAB/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Crash_ID", "F_1000_Dam", "Active_Sch", "Adjusted_A", "Adjusted_P"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-collisions-severity/rgvmpo-collisions-severity.parquet')
LIMIT 10;
```
