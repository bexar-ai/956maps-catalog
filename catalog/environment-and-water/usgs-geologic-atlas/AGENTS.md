# AGENTS.md — USGS Geologic Atlas of Texas (1:250K) — Cameron County

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-geologic-atlas/usgs-geologic-atlas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-geologic-atlas/collection.json`
- **Upstream Source:** https://txgeo.usgs.gov/

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ROCKUNIT_CD", "BEG_ORIGIN_CD", "ROCKUNIT_ID", "C", "M"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-geologic-atlas/usgs-geologic-atlas.parquet')
LIMIT 10;
```
