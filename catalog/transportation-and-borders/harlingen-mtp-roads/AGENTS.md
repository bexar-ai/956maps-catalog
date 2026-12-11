# AGENTS.md — City of Harlingen Proposed Master Thoroughfare Plan Roads

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/harlingen-mtp-roads/harlingen-mtp-roads.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/harlingen-mtp-roads/collection.json`
- **Upstream Source:** https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Proposed_MTP/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FNODE_", "TNODE_", "LPOLY_", "RPOLY_", "LENGTH"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/harlingen-mtp-roads/harlingen-mtp-roads.parquet')
LIMIT 10;
```
