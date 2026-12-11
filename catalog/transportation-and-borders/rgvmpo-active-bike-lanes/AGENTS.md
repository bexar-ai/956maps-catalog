# AGENTS.md — RGVMPO Regional On-Street Bicycle Facilities

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-active-bike-lanes/rgvmpo-active-bike-lanes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-active-bike-lanes/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/ActiveTranspoFacWeb_gdb/FeatureServer/2

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "ST_NAME_1", "PROTECTED_1", "FROM1", "TO_"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-active-bike-lanes/rgvmpo-active-bike-lanes.parquet')
LIMIT 10;
```
