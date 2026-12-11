# AGENTS.md — City of Brownsville Sidewalk Network

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-sidewalks/cob-sidewalks.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-sidewalks/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Developer_Map_Ver02_WFL1/FeatureServer/10

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ASSETID", "IMAGE_", "STREET", "CONDITION", "COMMENT_"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-sidewalks/cob-sidewalks.parquet')
LIMIT 10;
```
