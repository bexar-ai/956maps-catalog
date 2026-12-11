# AGENTS.md — USGS Watershed Boundary Dataset (WBD) HUC-12 Subwatersheds (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-wbd-watersheds/usgs-wbd-watersheds.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-wbd-watersheds/collection.json`
- **Upstream Source:** https://www.usgs.gov/national-hydrography/watershed-boundary-dataset

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "tnmid", "metasourceid", "sourcedatadesc", "sourceoriginator", "loaddate"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-wbd-watersheds/usgs-wbd-watersheds.parquet')
LIMIT 10;
```
