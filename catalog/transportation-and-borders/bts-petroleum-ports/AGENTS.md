# AGENTS.md — BTS / EIA Petroleum Ports (Port of Brownsville)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-petroleum-ports/bts-petroleum-ports.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-petroleum-ports/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/Petroleum_Ports/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "NAME", "STATE", "TYPE", "STATUS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-petroleum-ports/bts-petroleum-ports.parquet')
LIMIT 10;
```
