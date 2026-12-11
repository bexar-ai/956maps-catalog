# AGENTS.md — City of Harlingen Single-Member City Commission Districts

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-districts/harlingen-districts.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-districts/collection.json`
- **Upstream Source:** https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Single_Member_Districts_2022/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "DISTRICT", "ID", "NAME", "WEBSITE", "ADDRESS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-districts/harlingen-districts.parquet')
LIMIT 10;
```
