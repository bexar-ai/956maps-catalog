# AGENTS.md — City of South Padre Island Public Beach Parking

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/spi-beach-parking/spi-beach-parking.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/spi-beach-parking/collection.json`
- **Upstream Source:** https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/11

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OBJECTID", "Access", "Spaces"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/spi-beach-parking/spi-beach-parking.parquet')
LIMIT 10;
```
