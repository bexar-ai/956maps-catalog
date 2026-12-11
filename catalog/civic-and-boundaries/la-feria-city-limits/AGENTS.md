# AGENTS.md — City of La Feria City Limits

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-city-limits/la-feria-city-limits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-city-limits/collection.json`
- **Upstream Source:** https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_CITY_LIMITS_VIEW/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "CITY"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-city-limits/la-feria-city-limits.parquet')
LIMIT 10;
```
