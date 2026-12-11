# AGENTS.md — RGVMPO Hurricane Evacuation Routes

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-resiliency-evac/rgvmpo-resiliency-evac.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-resiliency-evac/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/StoryMap_for_Identifying_a_Resilient_Transportation_System_WFL1/FeatureServer/15

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "RTE_RB_NM", "ROUTE_TYPE", "Longitude", "Latitude"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-resiliency-evac/rgvmpo-resiliency-evac.parquet')
LIMIT 10;
```
