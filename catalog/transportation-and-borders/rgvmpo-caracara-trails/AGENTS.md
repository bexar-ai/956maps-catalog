# AGENTS.md — Lower Rio Grande Valley Caracara Trails Network

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-caracara-trails/rgvmpo-caracara-trails.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-caracara-trails/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Caracara_Trails_Map/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Miles", "MilesDec", "SOURCE_ID", "SOURCETYPE", "Route_Type"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-caracara-trails/rgvmpo-caracara-trails.parquet')
LIMIT 10;
```
