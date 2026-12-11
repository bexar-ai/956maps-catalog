# AGENTS.md — NOAA CO-OPS Coastal Tide & Storm Surge Telemetry Stations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-tide-stations/noaa-tide-stations.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-tide-stations/collection.json`
- **Upstream Source:** https://tidesandcurrents.noaa.gov/

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "station_id", "station_name", "state", "latitude", "longitude"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-tide-stations/noaa-tide-stations.parquet')
LIMIT 10;
```
