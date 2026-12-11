# AGENTS.md — City of South Padre Island Public Beach Accesses

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-beach-accesses/spi-beach-accesses.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-beach-accesses/collection.json`
- **Upstream Source:** https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "Access", "Includes"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-beach-accesses/spi-beach-accesses.parquet')
LIMIT 10;
```
