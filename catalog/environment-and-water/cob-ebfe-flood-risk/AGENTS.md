# AGENTS.md — Brownsville / Cameron County Estimated Base Flood Elevation (EBFE) Risk

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-ebfe-flood-risk/cob-ebfe-flood-risk.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-ebfe-flood-risk/collection.json`
- **Upstream Source:** https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/EBFE_Flood_Extent_Risk/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=2048`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "sfha_tf", "version_id", "v_datum", "est_risk", "source_cit"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-ebfe-flood-risk/cob-ebfe-flood-risk.parquet')
LIMIT 10;
```
