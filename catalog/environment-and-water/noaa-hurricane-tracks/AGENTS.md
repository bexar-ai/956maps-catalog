# AGENTS.md — NOAA Historic Tropical Cyclone & Hurricane Tracks (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-hurricane-tracks/noaa-hurricane-tracks.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-hurricane-tracks/collection.json`
- **Upstream Source:** https://www.nhc.noaa.gov/data/

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "om", "edat", "mt", "date", "time"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-hurricane-tracks/noaa-hurricane-tracks.parquet')
LIMIT 10;
```
