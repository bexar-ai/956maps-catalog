# AGENTS.md — Brownsville PUB Resaca Management Systems & Segments

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-systems/bpub-resaca-systems.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-systems/collection.json`
- **Upstream Source:** https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Systems_and_Segments/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "NAME", "S_NAME", "DREDGED_Q", "NOTES"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-systems/bpub-resaca-systems.parquet')
LIMIT 10;
```
