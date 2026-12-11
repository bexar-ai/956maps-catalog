# AGENTS.md — City of Harlingen Storm Sewer Lines

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-storm-sewer/harlingen-storm-sewer.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-storm-sewer/collection.json`
- **Upstream Source:** https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Storm_Drain/FeatureServer/7

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "PIPE_ID", "LINK", "INLET_NODE", "OUTLET_NOD", "SHAPE_1"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-storm-sewer/harlingen-storm-sewer.parquet')
LIMIT 10;
```
