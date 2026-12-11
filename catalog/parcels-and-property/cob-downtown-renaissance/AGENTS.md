# AGENTS.md — City of Brownsville Downtown Renaissance Master Plan Area

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-downtown-renaissance/cob-downtown-renaissance.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-downtown-renaissance/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Downtown_Renaissance_Master_Plan/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "Name", "Descriptio", "Acres", "Label"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-downtown-renaissance/cob-downtown-renaissance.parquet')
LIMIT 10;
```
