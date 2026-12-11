# AGENTS.md — Cameron County Authoritative 9-1-1 Street Centerlines

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-streets-911/cameron-streets-911.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-streets-911/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/STREETS/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "Street", "FromLeft", "ToLeft", "FromRight"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cameron-streets-911/cameron-streets-911.parquet')
LIMIT 10;
```
