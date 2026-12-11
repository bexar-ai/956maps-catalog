# AGENTS.md — City of Brownsville Bicycle Facilities

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bike-facilities/cob-bike-facilities.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bike-facilities/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/2022_Bicycle__Sidewalk__and_Trails_Map_WFL1/FeatureServer/1

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "NAME", "TYPE", "PROTECTED", "WIDTH"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bike-facilities/cob-bike-facilities.parquet')
LIMIT 10;
```
