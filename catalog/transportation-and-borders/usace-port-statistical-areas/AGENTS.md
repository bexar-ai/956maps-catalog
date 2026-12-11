# AGENTS.md — USACE Port Statistical Areas (Brownsville, Port Isabel & Harlingen)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-port-statistical-areas/usace-port-statistical-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-port-statistical-areas/collection.json`
- **Upstream Source:** https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Port_Statistical_Area/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FEATUREDESCRIPTION", "FEATURENAME", "MEDIAID", "METADATAID", "PORTIDPK"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-port-statistical-areas/usace-port-statistical-areas.parquet')
LIMIT 10;
```
