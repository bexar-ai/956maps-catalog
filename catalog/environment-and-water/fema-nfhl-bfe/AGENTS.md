# AGENTS.md — FEMA NFHL Base Flood Elevation (BFE) Lines (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-bfe/fema-nfhl-bfe.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-bfe/collection.json`
- **Upstream Source:** https://msc.fema.gov/portal/home

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "DFIRM_ID", "VERSION_ID", "BFE_LN_ID", "ELEV", "LEN_UNIT"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-bfe/fema-nfhl-bfe.parquet')
LIMIT 10;
```
