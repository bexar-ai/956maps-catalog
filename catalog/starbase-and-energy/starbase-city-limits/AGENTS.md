# AGENTS.md — City of Starbase, TX Municipal Boundary (Incorporated May 2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/starbase-city-limits/starbase-city-limits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/starbase-city-limits/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/Space_X_City_Limits/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "DocName", "DocUpdate"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/starbase-city-limits/starbase-city-limits.parquet')
LIMIT 10;
```
