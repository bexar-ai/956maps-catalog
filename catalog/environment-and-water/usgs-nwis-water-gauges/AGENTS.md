# AGENTS.md — USGS NWIS Stream, Resaca & Groundwater Monitoring Stations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-nwis-water-gauges/usgs-nwis-water-gauges.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-nwis-water-gauges/collection.json`
- **Upstream Source:** https://waterdata.usgs.gov/tx/nwis/rt

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "agency_cd", "site_no", "station_nm", "site_tp_cd", "dec_lat_va"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-nwis-water-gauges/usgs-nwis-water-gauges.parquet')
LIMIT 10;
```
