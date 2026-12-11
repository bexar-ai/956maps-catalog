# AGENTS.md — City of South Padre Island City Limits

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/spi-city-limits/spi-city-limits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/spi-city-limits/collection.json`
- **Upstream Source:** https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map11_04__5_WFL1/FeatureServer/7

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/spi-city-limits/spi-city-limits.parquet')
LIMIT 10;
```
